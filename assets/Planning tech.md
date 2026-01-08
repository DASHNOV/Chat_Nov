# 📊 Planning technique – Projet Chatbot IA interne (on-premise)

## Informations générales
- **Durée estimée** : 16 semaines  
- **Type de projet** : IA interne – RAG – On-premise  
- **Objectif** : Déployer un chatbot IA sécurisé, basé sur les documents internes (SharePoint), sans exposition des données à l’extérieur  
- **Public cible** : DSI, équipes IT, chefs de projet, sécurité, architecture SI  

---

## 🔹 Phase 0 – Préparation et cadrage technique (Semaine 1 à 2)

### Objectif
Définir et valider l’architecture technique cible ainsi que les contraintes de sécurité avant tout déploiement.

### Tâches
- Analyse des contraintes du SI existant
- Choix du mode d’hébergement (VM, bare metal)
- Validation des contraintes réseau et sécurité
- Sélection du modèle LLM (Mistral, Llama, etc.)
- Sélection de la stack RAG (LangChain, LlamaIndex)
- Choix de la base vectorielle (Qdrant, FAISS)
- Validation finale de l’architecture

### Livrables
- Architecture technique validée
- Stack technologique figée
- Accord DSI / sécurité

---

## 🔹 Phase 1 – Mise en place de l’infrastructure (Semaine 3 à 4)

### Objectif
Disposer d’un environnement technique stable et sécurisé pour héberger l’IA.

### Tâches
- Provisionnement du serveur (CPU, GPU, RAM, stockage)
- Installation et sécurisation de l’OS
- Configuration réseau (VLAN, firewall, accès internes)
- Installation Docker / Kubernetes (si applicable)
- Déploiement du serveur LLM (Ollama, vLLM)
- Installation de la base vectorielle
- Tests de performance initiaux

### Livrables
- Serveur IA opérationnel
- Modèle LLM fonctionnel en local
- Base vectorielle accessible

---

## 🔹 Phase 2 – Pipeline documentaire SharePoint → IA (Semaine 5 à 7)

### Objectif
Mettre en place le pipeline d’ingestion et d’indexation des documents internes.

### Tâches
- Cartographie des espaces documentaires SharePoint
- Définition du périmètre documentaire du POC
- Extraction des documents (API ou export)
- Nettoyage et normalisation des contenus
- Découpage des documents en segments sémantiques
- Vectorisation des contenus
- Indexation dans la base vectorielle
- Tests de recherche sémantique

### Livrables
- Pipeline d’ingestion automatisé
- Base documentaire indexée
- Recherche sémantique fonctionnelle

---

## 🔹 Phase 3 – Moteur conversationnel et RAG (Semaine 8 à 10)

### Objectif
Rendre le chatbot capable de répondre de manière pertinente et fiable à partir des documents internes.

### Tâches
- Implémentation de la logique RAG
- Connexion LLM ↔ base vectorielle
- Gestion du contexte conversationnel
- Rédaction du prompt système (personnalité, règles)
- Gestion des réponses sans source documentaire
- Mise en place des citations et références
- Tests fonctionnels et qualité des réponses

### Livrables
- Chatbot fonctionnel basé sur les documents
- Réponses contextualisées et sourcées
- Personnalité IA maîtrisée

---

## 🔹 Phase 4 – Sécurité, accès et gouvernance (Semaine 11 à 12)

### Objectif
Sécuriser l’accès au chatbot et garantir la conformité réglementaire.

### Tâches
- Mise en place de l’authentification (AD / LDAP)
- Gestion des rôles et profils utilisateurs
- Restriction d’accès par périmètre documentaire
- Journalisation des requêtes
- Gestion des logs et conformité RGPD
- Tests de sécurité et de cloisonnement

### Livrables
- Accès sécurisé et contrôlé
- Traçabilité conforme RGPD
- Validation sécurité

---

## 🔹 Phase 5 – Interface utilisateur et intégration (Semaine 13 à 14)

### Objectif
Mettre à disposition une interface simple et accessible aux utilisateurs internes.

### Tâches
- Choix de l’interface (web interne, intranet, Teams)
- Développement de l’interface utilisateur
- Connexion interface ↔ API chatbot
- Gestion des erreurs et cas limites
- Tests utilisateurs techniques

### Livrables
- Interface fonctionnelle
- Accès utilisateur final opérationnel

---

## 🔹 Phase 6 – Tests pilotes et optimisation (Semaine 15 à 16)

### Objectif
Valider le fonctionnement global avant généralisation.

### Tâches
- Tests avec les utilisateurs pilotes
- Analyse de la qualité des réponses
- Optimisation des paramètres du modèle
- Ajustement de l’index documentaire
- Préparation du passage en production

### Livrables
- Rapport de POC
- Décision Go / No-Go
- Solution prête pour déploiement élargi

---

## 📈 Vision Gantt synthétique

---

## ⚠️ Points techniques critiques
- La qualité des documents conditionne la qualité des réponses
- Le RAG apporte plus de valeur que la taille du modèle
- La sécurité doit être intégrée dès la conception
- Le GPU améliore l’expérience mais n’est pas obligatoire au POC

---

## 📌 Conclusion
Ce planning technique permet un déploiement progressif, sécurisé et maîtrisé d’un chatbot IA interne, aligné avec les exigences SI et réglementaires de l’entreprise.