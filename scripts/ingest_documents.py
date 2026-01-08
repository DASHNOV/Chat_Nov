import os
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, UnstructuredExcelLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

# Configuration
DOCUMENTS_PATH = "documents/raw"
VECTORSTORE_PATH = "vectorstore"

def load_documents():
    """Charge tous les documents du dossier raw"""
    documents = []
    
    for filename in os.listdir(DOCUMENTS_PATH):
        file_path = os.path.join(DOCUMENTS_PATH, filename)
        
        print(f"📄 Chargement de : {filename}")
        
        try:
            if filename.endswith('.pdf'):
                loader = PyPDFLoader(file_path)
            elif filename.endswith('.docx'):
                loader = Docx2txtLoader(file_path)
            elif filename.endswith(('.xlsx', '.xls')):
                loader = UnstructuredExcelLoader(file_path)
            else:
                print(f"⚠️  Format non supporté : {filename}")
                continue
            
            docs = loader.load()
            documents.extend(docs)
            print(f"✅ {len(docs)} pages/sections chargées")
            
        except Exception as e:
            print(f"❌ Erreur avec {filename}: {str(e)}")
    
    return documents

def split_documents(documents):
    """Découpe les documents en segments"""
    print("\n🔄 Découpage des documents en segments...")
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    
    chunks = text_splitter.split_documents(documents)
    print(f"📊 {len(chunks)} segments créés")
    return chunks

def create_vectorstore(chunks):
    """Crée la base vectorielle"""
    print("🔄 Création des embeddings...")
    
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    
    vectorstore = FAISS.from_documents(chunks, embeddings)
    
    # Sauvegarde
    os.makedirs(VECTORSTORE_PATH, exist_ok=True)
    vectorstore.save_local(VECTORSTORE_PATH)
    
    print(f"✅ Base vectorielle sauvegardée dans {VECTORSTORE_PATH}")

def main():
    print("🚀 Démarrage de l'ingestion des documents...\n")
    
    # 1. Chargement
    documents = load_documents()
    print(f"\n📚 {len(documents)} documents chargés\n")
    
    if len(documents) == 0:
        print("❌ Aucun document trouvé !")
        return
    
    # 2. Découpage
    chunks = split_documents(documents)
    
    # 3. Vectorisation
    create_vectorstore(chunks)
    
    print("\n✅ Ingestion terminée !")

if __name__ == "__main__":
    main()
