# ChatBot - Extraction de Texte PDF avec Filtrage

## Description

Ce projet permet d'extraire du texte à partir de fichiers PDF, y compris ceux qui contiennent des images, en utilisant l'OCR (Reconnaissance Optique de Caractères). Il inclut également un système de filtrage pour supprimer les caractères arabes du texte extrait.

## Fonctionnalités

- **Extraction de texte PDF** : Support des PDF textuels et image-based
- **OCR multilingue** : Reconnaissance de texte en français et arabe
- **Filtrage automatique** : Suppression des caractères arabes
- **Organisation par catégories** : Traitement automatique des dossiers et sous-dossiers
- **Export CSV** : Génération de fichiers CSV structurés

## Structure du Projet

```
ChatBot/
├── src/
│   ├── data/                    # Fichiers CSV générés
│   ├── extraction_text.py       # Script principal d'extraction
│   ├── filtre_francais.py      # Script de filtrage des caractères arabes
│   └── pdf/                     # Dossiers PDF organisés par catégories
├── requirements.txt             # Toutes les dépendances Python
├── requirements-minimal.txt     # Dépendances minimales essentielles
├── install.py                   # Script d'installation automatique
└── README.md                   # Ce fichier
```

## Prérequis

### Logiciels requis
- **Python 3.7+**
- **Tesseract OCR** : Moteur de reconnaissance optique de caractères
- **Poppler** (optionnel) : Pour la conversion PDF vers image

### Installation de Tesseract OCR

#### Windows
```bash
winget install --id UB-Mannheim.TesseractOCR
```

#### Linux
```bash
sudo apt-get install tesseract-ocr
```

#### macOS
```bash
brew install tesseract
```

### Fichiers de langue Tesseract

Téléchargez et placez les fichiers suivants dans le dossier `tessdata` de Tesseract :
- `fra.traineddata` (français)
- `ara.traineddata` (arabe)
- `eng.traineddata` (anglais)

## Installation

### Option 1 : Installation automatique (Recommandée)

```bash
# Cloner le repository
git clone https://github.com/PyQuar/ChatBot.git
cd ChatBot

# Lancer le script d'installation automatique
python install.py
```

### Option 2 : Installation manuelle

1. **Cloner le repository**
```bash
git clone https://github.com/PyQuar/ChatBot.git
cd ChatBot
```

2. **Installer les dépendances minimales**
```bash
pip install -r requirements-minimal.txt
```

3. **Installer toutes les dépendances (optionnel)**
```bash
pip install -r requirements.txt
```

4. **Vérifier l'installation de Tesseract**
```bash
tesseract --version
```

## Utilisation

### 1. Extraction de texte des PDF

```bash
python src/extraction_text.py
```

Ce script va :
- Parcourir récursivement tous les dossiers PDF
- Extraire le texte de chaque PDF
- Utiliser l'OCR pour les PDF image-based
- Générer un fichier CSV `src/data/texte_brut.csv`

### 2. Filtrage des caractères arabes

```bash
python src/filtre_francais.py
```

Ce script va :
- Lire le fichier `texte_brut.csv`
- Supprimer tous les caractères arabes
- Générer un fichier CSV `src/data/texte_sans_arabe.csv`

## Fichiers de Sortie

- **`texte_brut.csv`** : Texte extrait brut (peut contenir du français et de l'arabe)
- **`texte_sans_arabe.csv`** : Texte filtré sans caractères arabes

### Structure des CSV

| Colonne | Description |
|---------|-------------|
| `categorie_principale` | Catégorie principale du PDF |
| `sous_categorie` | Sous-catégorie du PDF |
| `categorie_complete` | Chemin complet de la catégorie |
| `fichier` | Nom du fichier PDF |
| `chemin_relatif` | Chemin relatif du fichier |
| `chemin_complet` | Chemin absolu du fichier |
| `taille_fichier_mb` | Taille du fichier en MB |
| `texte` | Texte extrait du PDF |

## Fichiers de Requirements

### requirements-minimal.txt
Contient uniquement les packages essentiels pour le fonctionnement de base :
- **PyMuPDF** : Extraction de texte PDF
- **pytesseract** : Interface OCR
- **Pillow** : Traitement d'images
- **pandas** : Manipulation de données
- **pathlib2** : Gestion des chemins
- **regex** : Expressions régulières

### requirements.txt
Contient tous les packages, y compris :
- Packages de développement et tests
- Outils de documentation
- Linting et formatage de code
- Packages de sécurité et optimisation

### install.py
Script d'installation automatique qui :
- Vérifie la version Python
- Détecte l'installation de Tesseract
- Installe les packages automatiquement
- Crée les dossiers nécessaires

## Configuration

Si Tesseract n'est pas dans votre PATH, modifiez le chemin dans `src/extraction_text.py` :

```python
TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH
```

### Langues OCR

Le script utilise automatiquement les langues disponibles dans cet ordre :
1. Français + Arabe (`fra+ara`)
2. Français seul (`fra`)
3. Arabe seul (`ara`)
4. Anglais (`eng`)
5. Aucune langue spécifiée

## Dépannage

### Erreur "tesseract is not installed"
- Vérifiez que Tesseract est installé
- Vérifiez que le chemin est correct dans le script

### Erreur "Failed loading language"
- Vérifiez que les fichiers `.traineddata` sont dans le dossier `tessdata`
- Redémarrez votre terminal après installation

### Caractères illisibles dans le CSV
- Utilisez le script de filtrage pour nettoyer le texte
- Vérifiez que l'OCR fonctionne correctement

## Contribution

1. Fork le projet
2. Créez une branche pour votre fonctionnalité
3. Committez vos changements
4. Poussez vers la branche
5. Ouvrez une Pull Request

## Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## Support

Pour toute question ou problème :
- Ouvrez une issue sur GitHub
- Vérifiez la section dépannage
- Consultez la documentation Tesseract

## Changelog

### Version 1.0.0
- Extraction de texte PDF avec OCR
- Support multilingue (français/arabe)
- Filtrage automatique des caractères arabes
- Organisation par catégories
- Export CSV structuré
