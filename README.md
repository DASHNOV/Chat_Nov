# 🤖 Chatbot Novadis - Assistant IA Interne

> **Assistant conversationnel intelligent conçu pour accompagner les collaborateurs de Novadis en exploitant la base documentaire interne.**

---

## � Table des matières

- [✨ Points forts](#-points-forts)
- [🏗️ Architecture Technique](#️-architecture-technique)
- [🚀 Démarrage Rapide](#-démarrage-rapide)
- [🔧 Installation Détaillée](#-installation-détaillée)
- [📁 Structure du Projet](#-structure-du-projet)
- [🔒 Sécurité & Confidentialité](#-sécurité--confidentialité)
- [🛠️ Maintenance & Roadmap](#️-maintenance--roadmap)

---

## ✨ Points forts

Ce chatbot exploite la puissance du **RAG (Retrieval-Augmented Generation)** pour fournir des réponses précises et sourcées :

- 🔍 **Recherche Sémantique** : Interroge la base documentaire en langage naturel.
- 📚 **Sources Citées** : Chaque réponse inclut des références directes aux documents originaux.
- 🛡️ **100% Local** : Garantie de confidentialité absolue, aucune donnée ne quitte le réseau Novadis.
- ⚡ **Multi-format** : Support Natif des fichiers PDF, Word (.docx) et Excel (.xlsx).

---

## 🏗️ Architecture Technique

Le système repose sur une orchestration moderne de composants IA locaux :

```mermaid
graph TD
    User([Utilisateur]) --> UI[Interface Streamlit]
    UI --> LangChain{Orchestrateur LangChain}
    
    subgraph "Système RAG"
        LangChain --> FAISS[(Base Vectorielle FAISS)]
        LangChain --> Ollama[[Ollama / Mistral 7B]]
    end
    
    subgraph "Documents Sources"
        FAISS -.-> Docs[PDF / DOCX / XLSX]
    end
    
    style User fill:#f9f,stroke:#333,stroke-width:2px
    style UI fill:#bbf,stroke:#333,stroke-width:2px
    style Ollama fill:#dfd,stroke:#333,stroke-width:2px
```

**Composants clés :**
- **LangChain** : Framework d'orchestration.
- **FAISS** : Moteur de recherche vectorielle.
- **Sentence-Transformers** : Modèle d'embeddings (`all-MiniLM-L6-v2`).
- **Ollama + Mistral** : LLM local haute performance.

---

## � Démarrage Rapide

1. **Installer Ollama** et charger le modèle :
   ```bash
   ollama pull mistral
   ```
2. **Indexer les documents** (placez-les dans `documents/raw/` au préalable) :
   ```bash
   python scripts/ingest_documents.py
   ```
3. **Lancer le Chatbot** :
   ```bash
   streamlit run scripts/chatbot.py
   ```

---

## � Installation Détaillée

### 1️⃣ Configuration de l'environnement

```bash
# Création et activation de l'environnement virtuel
python -m venv venv
.\venv\Scripts\activate  # Windows
source venv/bin/activate # Linux/macOS
```

### 2️⃣ Installation des dépendances

```bash
pip install -r requirements.txt
```

> [!NOTE]
> Le fichier `requirements.txt` inclut LangChain (v0.1.0), FAISS, Streamlit et les bibliothèques de traitement documentaire (PyPDF, python-docx, openpyxl).

---

## � Structure du Projet

```text
chatbot-novadis/
├── documents/
│   ├── raw/                # 📂 Documents sources à indexer
│   └── processed/          # 📂 Cache des documents traités
├── scripts/
│   ├── ingest_documents.py # ⚙️ Pipeline d'ingestion (Indexation)
│   └── chatbot.py          # 🌐 Interface utilisateur Streamlit
├── vectorstore/            # 🧠 Base de données vectorielle (FAISS)
├── assets/                 # 🖼️ Ressources visuelles
└── requirements.txt        # 📦 Liste des dépendances
```

---

## 🔒 Sécurité & Confidentialité

La sécurité est au cœur de la conception du Chatbot Novadis :

- **Isolation Totale** : Le modèle IA fonctionne sans accès internet.
- **Transparence** : L'utilisateur peut vérifier l'extrait source utilisé pour générer la réponse.
- **Contrôle Local** : Les administrateurs gardent la pleine maîtrise des documents indexés.

> [!WARNING]
> En production, assurez-vous de restreindre l'accès réseau au port Streamlit (8501) et d'activer l'authentification.

---

## 🛠️ Maintenance & Roadmap

### Mettre à jour la base documentaire
Il suffit d'ajouter vos fichiers dans `documents/raw/` et de relancer le script d'indexation :
```bash
python scripts/ingest_documents.py
```

### Roadmap 2026
- [ ] **Phase 2** : Authentification AD/LDAP et gestion fine des droits d'accès.
- [ ] **Phase 3** : Connecteur SharePoint natif pour synchronisation automatique.
- [ ] **Phase 4** : Module de résumé automatique et export PDF des conversations.

---

## 📊 Performances (V0.1.0)

| Métrique | Valeur Typique |
| :--- | :--- |
| **Documents indexés** | 170+ |
| **Segments vectorisés** | ~380 |
| **Temps de réponse** | 2-5 secondes |
| **Précision (Sources)** | > 95% |

---

## 🤝 Support

Pour toute assistance technique, veuillez contacter l'**équipe DSI Novadis**.

---
**Version** : 0.1.0 (POC)  
**Date** : Janvier 2026  
**Équipe** : DSI Novadis
