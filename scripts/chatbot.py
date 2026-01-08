import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.llms import Ollama

# Configuration
VECTORSTORE_PATH = "vectorstore"

@st.cache_resource
def load_vectorstore():
    """Charge la base vectorielle"""
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.load_local(
        VECTORSTORE_PATH, 
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstore

@st.cache_resource
def load_llm():
    """Charge le modèle Ollama"""
    return Ollama(model="mistral", temperature=0.3)

def search_documents(query, vectorstore, k=3):
    """Recherche dans la base vectorielle"""
    docs = vectorstore.similarity_search(query, k=k)
    return docs

def generate_answer(query, docs, llm):
    """Génère une réponse à partir des documents trouvés"""
    context = "\n\n".join([f"Document {i+1}:\n{doc.page_content}" for i, doc in enumerate(docs)])
    
    prompt = f"""Tu es un assistant IA interne de Novadis. Réponds à la question en te basant UNIQUEMENT sur les documents fournis.

Documents de référence:
{context}

Question: {query}

Réponse:"""
    
    response = llm.invoke(prompt)
    return response, docs

def main():
    st.set_page_config(
        page_title="Chatbot Novadis",
        page_icon="🤖",
        layout="wide"
    )
    
    st.title("🤖 Assistant Novadis")
    st.markdown("Posez vos questions sur les documents internes")
    
    # Chargement des ressources
    vectorstore = load_vectorstore()
    llm = load_llm()
    
    # Initialisation
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Affichage de l'historique
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if "sources" in message:
                with st.expander("📚 Sources"):
                    for i, doc in enumerate(message["sources"], 1):
                        st.markdown(f"**Source {i}:** {doc.metadata.get('source', 'Inconnu')}")
                        st.text(doc.page_content[:300] + "...")
    
    # Input utilisateur
    if prompt := st.chat_input("Votre question..."):
        # Affiche la question
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Génère la réponse
        with st.chat_message("assistant"):
            with st.spinner("Recherche dans les documents..."):
                # Recherche
                docs = search_documents(prompt, vectorstore)
                
                # Génération
                answer, sources = generate_answer(prompt, docs, llm)
                
                st.markdown(answer)
                
                # Affiche les sources
                with st.expander("📚 Sources"):
                    for i, doc in enumerate(sources, 1):
                        st.markdown(f"**Source {i}:** {doc.metadata.get('source', 'Inconnu')}")
                        st.text(doc.page_content[:300] + "...")
        
        st.session_state.messages.append({
            "role": "assistant", 
            "content": answer,
            "sources": sources
        })

if __name__ == "__main__":
    main()
