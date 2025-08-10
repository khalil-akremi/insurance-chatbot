#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script d'installation automatique pour ChatBot
Installe tous les packages nécessaires et vérifie la configuration
"""

import subprocess
import sys
import os
import platform
from pathlib import Path

def run_command(command, description):
    """Exécute une commande et affiche le résultat"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} réussi")
            return True
        else:
            print(f"❌ {description} échoué: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Erreur lors de {description}: {e}")
        return False

def check_python_version():
    """Vérifie la version de Python"""
    print("🐍 Vérification de la version Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 7:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - Version compatible")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Version trop ancienne (minimum 3.7)")
        return False

def check_tesseract():
    """Vérifie si Tesseract est installé"""
    print("🔍 Vérification de Tesseract OCR...")
    
    # Essayer de trouver Tesseract
    tesseract_paths = [
        "tesseract",
        r"C:\Program Files\Tesseract-OCR\tesseract.exe",
        r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe"
    ]
    
    for path in tesseract_paths:
        try:
            result = subprocess.run([path, "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ Tesseract trouvé: {path}")
                print(f"   Version: {result.stdout.strip()}")
                return True
        except:
            continue
    
    print("❌ Tesseract non trouvé")
    print("   Installez-le avec: winget install --id UB-Mannheim.TesseractOCR")
    return False

def install_packages(requirements_file):
    """Installe les packages depuis un fichier requirements"""
    print(f"📦 Installation des packages depuis {requirements_file}...")
    
    if not Path(requirements_file).exists():
        print(f"❌ Fichier {requirements_file} non trouvé")
        return False
    
    return run_command(f"pip install -r {requirements_file}", f"Installation depuis {requirements_file}")

def create_data_directory():
    """Crée le dossier data s'il n'existe pas"""
    data_dir = Path("src/data")
    if not data_dir.exists():
        print("📁 Création du dossier data...")
        data_dir.mkdir(parents=True, exist_ok=True)
        print("✅ Dossier data créé")
    else:
        print("✅ Dossier data existe déjà")

def main():
    """Fonction principale d'installation"""
    print("🚀 Installation de ChatBot - Extraction de Texte PDF avec OCR")
    print("=" * 60)
    
    # Vérifications système
    if not check_python_version():
        print("❌ Installation arrêtée - Python 3.7+ requis")
        return
    
    if not check_tesseract():
        print("⚠️  Tesseract non installé - Certaines fonctionnalités ne fonctionneront pas")
        print("   Continuez l'installation et installez Tesseract plus tard")
    
    # Installation des packages
    print("\n📦 Installation des packages...")
    
    # Essayer d'abord l'installation minimale
    if install_packages("requirements-minimal.txt"):
        print("✅ Installation minimale réussie")
        
        # Demander si l'utilisateur veut installer les packages complets
        response = input("\n❓ Voulez-vous installer tous les packages (y compris tests, docs, etc.) ? (o/n): ")
        if response.lower() in ['o', 'oui', 'y', 'yes']:
            if install_packages("requirements.txt"):
                print("✅ Installation complète réussie")
            else:
                print("⚠️  Installation complète échouée, mais l'installation minimale fonctionne")
    else:
        print("❌ Installation minimale échouée")
        return
    
    # Création des dossiers nécessaires
    create_data_directory()
    
    print("\n🎉 Installation terminée avec succès!")
    print("\n📋 Prochaines étapes:")
    print("   1. Assurez-vous que Tesseract est installé")
    print("   2. Placez les fichiers .traineddata dans le dossier tessdata de Tesseract")
    print("   3. Testez avec: python src/extraction_text.py")
    
    print("\n🔗 Documentation: https://github.com/PyQuar/ChatBot")
    print("📧 Support: Ouvrez une issue sur GitHub")

if __name__ == "__main__":
    main()
