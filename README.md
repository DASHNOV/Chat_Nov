# 🤖 Chatbot Novadis - Assistant IA Interne

Assistant conversationnel basé sur l'intelligence artificielle pour répondre aux questions des collaborateurs à partir des documents internes de Novadis.

---

## 📋 Table des matières

- [Vue d'ensemble](#vue-densemble)
- [Architecture](#architecture)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Utilisation](#utilisation)
- [Structure du projet](#structure-du-projet)
- [Fonctionnalités](#fonctionnalités)
- [Sécurité](#sécurité)
- [Maintenance](#maintenance)
- [Roadmap](#roadmap)

---

## 🎯 Vue d'ensemble

Ce chatbot permet aux collaborateurs de Novadis de :
- ✅ Interroger la base documentaire interne en langage naturel
- ✅ Obtenir des réponses précises avec références aux documents sources
- ✅ Gagner du temps dans la recherche d'information
- ✅ Garantir la confidentialité des données (hébergement 100% local)

**Technologie :** RAG (Retrieval-Augmented Generation) avec modèle IA local (Mistral via Ollama)

---

## 🏗️ Architecture
┌─────────────────┐
│   Utilisateur   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Streamlit UI  │ ← Interface web
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│          Pipeline RAG               │
│  ┌──────────────┐  ┌─────────────┐ │
│  │ Vectorstore  │  │  Ollama LLM │ │
│  │   (FAISS)    │  │  (Mistral)  │ │
│  └──────────────┘  └─────────────┘ │
└─────────────────────────────────────┘
         │
         ▼
┌─────────────────┐
│    Documents    │ ← SharePoint / PDF / DOCX / XLSX
│     Sources     │
└─────────────────┘

**Composants clés :**
- **LangChain** : Framework d'orchestration IA
- **FAISS** : Base vectorielle pour la recherche sémantique
- **Sentence-Transformers** : Modèle d'embeddings (all-MiniLM-L6-v2)
- **Ollama + Mistral** : Modèle de langage local (7B paramètres)
- **Streamlit** : Interface utilisateur web

---

## 🔧 Prérequis

### Système
- **OS** : Windows 10/11, Linux, macOS
- **RAM** : 8 GB minimum (16 GB recommandé)
- **Stockage** : 10 GB libres
- **Python** : 3.10 ou supérieur

### Logiciels
- **Ollama** : [Télécharger ici](https://ollama.ai)
- **Git** (optionnel)

---

## 📦 Installation

### 1️⃣ Cloner ou créer le projet

```bash
mkdir chatbot-novadis
cd chatbot-novadis
2️⃣ Créer un environnement virtuel Python
Windows :
python -m venv venv
.\venv\Scripts\activate
Linux/macOS :
python3 -m venv venv
source venv/bin/activate
3️⃣ Installer les dépendances
pip install --upgrade pip
pip install -r requirements.txt
Contenu de requirements.txt :
langchain==0.1.0
langchain-community==0.0.10
langchain-huggingface==0.0.1
faiss-cpu==1.7.4
pypdf==3.17.4
docx2txt==0.8
python-docx==1.1.0
openpyxl==3.1.2
pandas==2.1.4
streamlit==1.29.0
sentence-transformers==2.2.2
msoffcrypto-tool==5.0.1
4️⃣ Installer et configurer Ollama
Windows/macOS :

Télécharger depuis ollama.ai
Installer le logiciel
Télécharger le modèle Mistral :

ollama pull mistral
Linux :
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull mistral
Vérification :
ollama list
✅ Vous devez voir mistral dans la liste

🚀 Utilisation
Étape 1 : Préparer les documents
Placez vos documents dans le dossier documents/raw/ :

PDF (.pdf)
Word (.docx)
Excel (.xlsx)

documents/
└── raw/
    ├── procedure_active_directory.docx
    ├── manuel_amadeus8.pdf
    └── fiche_synthese.xlsx
Étape 2 : Ingestion des documents
Lancez le script d'indexation :
python scripts/ingest_documents.py
Ce que fait ce script :

✅ Charge tous les documents du dossier documents/raw/
✅ Découpe les documents en segments sémantiques
✅ Génère les embeddings (vectorisation)
✅ Sauvegarde la base vectorielle dans vectorstore/

Sortie attendue :
🚀 Démarrage de l'ingestion des documents...
📄 Chargement de : manuel_amadeus8.pdf
✅ 80 pages/sections chargées
...
📚 174 documents chargés
🔄 Découpage des documents en segments...
📊 386 segments créés
✅ Base vectorielle sauvegardée dans vectorstore
✅ Ingestion terminée !
Étape 3 : Lancer le chatbot
streamlit run scripts/chatbot.py
Accès :

URL locale : http://localhost:8501
URL réseau : http://[votre-ip]:8501


📁 Structure du projet
chatbot-novadis/
├── documents/
│   ├── raw/                    # Documents sources (PDF, DOCX, XLSX)
│   └── processed/              # Documents nettoyés (optionnel)
├── scripts/
│   ├── ingest_documents.py     # Script d'indexation
│   └── chatbot.py              # Interface Streamlit
├── vectorstore/                # Base vectorielle FAISS (générée)
│   ├── index.faiss
│   └── index.pkl
├── venv/                       # Environnement Python virtuel
├── requirements.txt            # Dépendances Python
└── README.md                   # Ce fichier

✨ Fonctionnalités
Actuelles

✅ Ingestion automatique de PDF, DOCX, XLSX
✅ Recherche sémantique dans les documents
✅ Génération de réponses contextualisées
✅ Affichage des sources avec extraits
✅ Historique de conversation
✅ Interface web intuitive

En développement

🔄 Mise à jour automatique des documents
🔄 Gestion des droits d'accès par utilisateur
🔄 Connexion directe à SharePoint
🔄 Export des conversations
🔄 Statistiques d'utilisation


🔒 Sécurité
Principes

✅ Hébergement 100% local : Aucune donnée ne quitte le serveur
✅ Pas d'accès Internet : Le modèle IA fonctionne en local
✅ Données chiffrées au repos (recommandé pour production)
✅ Authentification (à implémenter en production)

Recommandations pour la production

 Ajouter une authentification (AD/LDAP)
 Activer HTTPS
 Restreindre l'accès réseau (firewall)
 Journaliser les accès
 Sauvegardes régulières de vectorstore/


🛠️ Maintenance
Ajouter de nouveaux documents

Placer les fichiers dans documents/raw/
Relancer l'ingestion :python scripts/ingest_documents.py

Redémarrer le chatbot

Mettre à jour le modèle IA
ollama pull mistral:latest
Nettoyer l'historique de conversation
L'historique est stocké en mémoire. Il se réinitialise au redémarrage de Streamlit.

🗺️ Roadmap
Phase 1 - POC ✅ (Actuel)

 Architecture de base
 Ingestion de documents
 Chatbot fonctionnel
 Interface Streamlit

Phase 2 - Sécurisation (Q1 2025)

 Authentification utilisateur
 Gestion des droits d'accès
 Chiffrement des données
 Journalisation complète

Phase 3 - Intégration (Q2 2025)

 Connexion SharePoint automatique
 Synchronisation temps réel
 API REST pour intégrations
 Plugin Microsoft Teams

Phase 4 - Intelligence (Q3 2025)

 Apprentissage des retours utilisateurs
 Suggestions proactives
 Analyse de pertinence automatique
 Résumés de documents


📊 Performances actuelles



Métrique
Valeur



Documents indexés
174


Segments vectorisés
386


Temps de réponse moyen
2-5 secondes


Modèle IA
Mistral 7B


Taille de la base vectorielle
~50 MB



🤝 Support
Pour toute question ou problème :

Vérifier que Ollama est bien démarré : ollama list
Vérifier l'environnement virtuel : where python
Consulter les logs Streamlit
Contacter l'équipe IT Novadis


📝 Licence
Usage interne Novadis uniquement. Tous droits réservés.

🙏 Remerciements
Projet développé avec :

LangChain
Ollama
Streamlit
Hugging Face


Version : 0.1.0 (POC)Date : Janvier 2026Équipe : DSI Novadis