# 🤖 ChatBot Bancaire - Système RAG + LLM

Un système complet de chatbot bancaire utilisant la technologie RAG (Retrieval-Augmented Generation) avec un LLM local pour répondre aux questions des clients et générer des devis d'assurance.

## 🎯 Fonctionnalités

### ✨ Chatbot Intelligent
- **RAG (Retrieval-Augmented Generation)** : Recherche intelligente dans la base de connaissances
- **LLM Local** : Utilisation d'Ollama pour la génération de réponses
- **Embeddings Vectoriels** : ChromaDB pour la recherche sémantique
- **Sources Traçables** : Chaque réponse est liée à ses sources documentaires

### 📊 Génération de Devis
- **Calcul Automatique** : Application des règles métier bancaires
- **Facteurs de Risque** : Prise en compte de l'âge, profession, situation familiale
- **Historique Complet** : Sauvegarde de tous les devis générés
- **Export JSON** : Format structuré pour intégration

### 🔐 Sécurité et Authentification
- **JWT Tokens** : Authentification sécurisée
- **Rôles Utilisateurs** : Admin et conseiller
- **HTTPS Ready** : Configuration pour la production

### 🎨 Interface Moderne
- **React 18** : Interface utilisateur moderne et responsive
- **Tailwind CSS** : Design system cohérent
- **Feedback Utilisateur** : Système d'évaluation des réponses
- **Navigation Intuitive** : Dashboard, chat, devis, historique

## 🏗️ Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   Base de       │
│   React         │◄──►│   FastAPI       │◄──►│   Connaissances │
│                 │    │                 │    │   ChromaDB      │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │   LLM Local     │
                       │   Ollama        │
                       └─────────────────┘
```

## 🚀 Installation

### Prérequis

- **Python 3.8+**
- **Node.js 16+**
- **Ollama** (pour le LLM local)
- **Tesseract OCR** (déjà configuré)

### 1. Installation des Dépendances Python

```bash
# Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# ou
.venv\Scripts\activate     # Windows

# Installer les dépendances RAG
pip install -r requirements-rag.txt
```

### 2. Installation d'Ollama

```bash
# Télécharger depuis https://ollama.ai/
# Ou utiliser la commande :
curl -fsSL https://ollama.ai/install.sh | sh

# Télécharger un modèle
ollama pull llama2
```

### 3. Installation des Dépendances Frontend

```bash
cd src/frontend
npm install
```

## 🎮 Utilisation

### Démarrage Rapide

```bash
# Script de démarrage automatique
python start_system.py

# Ou démarrage manuel
cd src/api
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Dans un autre terminal
cd src/frontend
npm start
```

### Accès au Système

- **API Backend** : http://localhost:8000
- **Documentation API** : http://localhost:8000/docs
- **Frontend** : http://localhost:3000
- **Comptes de test** :
  - Admin : `admin@banque.com` / `admin123`
  - Conseiller : `conseiller@banque.com` / `conseiller123`

## 📚 Structure du Projet

```
ChatBot/
├── src/
│   ├── rag/                    # Système RAG
│   │   ├── embeddings.py       # Gestion des embeddings
│   │   ├── llm_manager.py      # Gestion du LLM
│   │   └── quotation_engine.py # Moteur de devis
│   ├── api/                    # API FastAPI
│   │   ├── main.py            # API principale
│   │   └── auth.py            # Authentification
│   ├── frontend/               # Interface React
│   │   ├── src/
│   │   │   ├── components/    # Composants React
│   │   │   └── contexts/      # Contexte d'auth
│   │   └── package.json
│   └── data/                   # Données extraites
│       └── texte_brut.csv     # Texte des PDFs
├── requirements-rag.txt        # Dépendances RAG
├── start_system.py            # Script de démarrage
└── README_CHATBOT.md          # Ce fichier
```

## 🔧 Configuration

### Variables d'Environnement

Créez un fichier `.env` dans le répertoire racine :

```env
# Sécurité
SECRET_KEY=votre-cle-secrete-tres-longue-et-complexe

# API
REACT_APP_API_URL=http://localhost:8000

# Base de données
CHROMA_DB_PATH=chroma_db
QUOTATION_DB_PATH=quotation_history.db

# LLM
OLLAMA_MODEL=llama2
```

### Configuration Ollama

```bash
# Modèles disponibles
ollama list

# Télécharger un modèle spécifique
ollama pull llama2:7b
ollama pull mistral:7b

# Modifier le modèle dans llm_manager.py
model_name = "mistral:7b"
```

## 📖 API Endpoints

### Authentification
- `POST /auth/register` - Inscription utilisateur
- `POST /auth/login` - Connexion
- `GET /auth/me` - Profil utilisateur

### Chatbot
- `POST /chat/ask` - Poser une question
- `POST /feedback/submit` - Donner un feedback

### Devis
- `POST /quotation/generate` - Générer un devis
- `GET /quotation/products` - Produits disponibles
- `GET /quotation/history` - Historique des devis

### Administration
- `GET /admin/stats` - Statistiques système
- `GET /health` - Santé de l'API

## 🧪 Tests

### Test des Composants

```bash
# Test du système d'embeddings
python -m src.rag.embeddings

# Test du gestionnaire LLM
python -m src.rag.llm_manager

# Test du moteur de devis
python -m src.rag.quotation_engine

# Test de l'authentification
python -m src.api.auth
```

### Test de l'API

```bash
# Vérifier la santé
curl http://localhost:8000/health

# Tester l'authentification
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@banque.com","password":"admin123"}'
```

## 🚀 Déploiement

### Production

1. **Variables d'environnement** : Configurez `SECRET_KEY` et autres variables sensibles
2. **Base de données** : Utilisez PostgreSQL ou MySQL au lieu de SQLite
3. **LLM** : Considérez un service cloud (OpenAI, Anthropic) pour la production
4. **HTTPS** : Configurez un reverse proxy (Nginx) avec SSL
5. **Monitoring** : Ajoutez des logs et métriques

### Docker (Optionnel)

```dockerfile
# Dockerfile pour l'API
FROM python:3.9-slim
WORKDIR /app
COPY requirements-rag.txt .
RUN pip install -r requirements-rag.txt
COPY src/ ./src/
CMD ["uvicorn", "src.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🔍 Dépannage

### Problèmes Courants

1. **Ollama ne répond pas**
   ```bash
   # Redémarrer le service
   sudo systemctl restart ollama
   # ou
   ollama serve
   ```

2. **Erreur de dépendances**
   ```bash
   # Réinstaller les packages
   pip install --force-reinstall -r requirements-rag.txt
   ```

3. **Problème de mémoire**
   - Utilisez un modèle plus petit : `ollama pull llama2:7b`
   - Augmentez la RAM disponible

4. **Erreur ChromaDB**
   ```bash
   # Supprimer et recréer la base
   rm -rf chroma_db/
   python -m src.rag.embeddings
   ```

### Logs et Debug

```python
# Activer les logs détaillés
import loguru
loguru.logger.add("debug.log", level="DEBUG")

# Vérifier la santé des composants
curl http://localhost:8000/health
```

## 📈 Améliorations Futures

- [ ] **Interface Admin** : Gestion des utilisateurs et statistiques
- [ ] **Export PDF** : Génération de devis en PDF
- [ ] **Intégration CRM** : Synchronisation avec les systèmes existants
- [ ] **Multi-langues** : Support arabe et autres langues
- [ ] **Analytics** : Analyse des questions et réponses
- [ ] **Webhooks** : Intégration avec d'autres services
- [ ] **Cache Redis** : Amélioration des performances
- [ ] **Tests Automatisés** : Suite de tests complète

## 🤝 Contribution

1. Fork le projet
2. Créez une branche feature (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 📞 Support

- **Issues GitHub** : Pour les bugs et demandes de fonctionnalités
- **Documentation** : `/docs` endpoint de l'API
- **Tests** : Vérifiez d'abord la santé du système

---

**🎉 Félicitations !** Votre chatbot bancaire est maintenant opérationnel avec un système RAG complet et une interface moderne.

**💡 Conseil** : Commencez par tester avec des questions simples sur vos produits d'assurance pour vérifier que le système fonctionne correctement.

