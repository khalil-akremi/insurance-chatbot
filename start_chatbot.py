#!/usr/bin/env python3
"""
Script de démarrage simple pour le ChatBot Bancaire
"""
import os
import sys
import webbrowser
import time
from pathlib import Path

def check_dependencies():
    """Vérifie les dépendances essentielles"""
    print("🔍 Vérification des dépendances...")
    
    required_packages = [
        ('fastapi', 'fastapi'),
        ('uvicorn', 'uvicorn'),
        ('pandas', 'pandas'),
        ('chromadb', 'chromadb'),
        ('sentence_transformers', 'sentence-transformers'),
        ('loguru', 'loguru')
    ]
    
    missing_packages = []
    
    for import_name, package_name in required_packages:
        try:
            __import__(import_name)
            print(f"✅ {package_name}")
        except ImportError:
            print(f"❌ {package_name} - MANQUANT")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n❌ Packages manquants: {', '.join(missing_packages)}")
        print("📦 Installez-les avec: pip install -r requirements-simple.txt")
        return False
    
    print("✅ Toutes les dépendances sont installées")
    return True

def check_csv_file():
    """Vérifie que le fichier CSV existe"""
    csv_path = "src/data/texte_brut.csv"
    if os.path.exists(csv_path):
        print(f"✅ Fichier CSV trouvé: {csv_path}")
        return True
    else:
        print(f"❌ Fichier CSV non trouvé: {csv_path}")
        return False

def start_api():
    """Démarre l'API FastAPI"""
    print("\n🚀 Démarrage de l'API...")
    
    try:
        # Importer et démarrer l'API
        from api_simple import app
        import uvicorn
        
        print("✅ API importée avec succès")
        print("🌐 L'API sera disponible sur: http://localhost:8000")
        print("📚 Documentation: http://localhost:8000/docs")
        
        # Démarrer l'API
        uvicorn.run(
            "api_simple:app",
            host="0.0.0.0",
            port=8000,
            reload=False,  # Désactiver le reload pour éviter les conflits
            log_level="info"
        )
        
    except Exception as e:
        print(f"❌ Erreur lors du démarrage de l'API: {e}")
        return False

def open_frontend():
    """Ouvre le frontend HTML dans le navigateur"""
    frontend_path = Path(__file__).parent / "frontend_simple.html"
    
    if frontend_path.exists():
        print(f"\n📱 Ouverture du frontend: {frontend_path}")
        webbrowser.open(f"file://{frontend_path.absolute()}")
        return True
    else:
        print(f"❌ Frontend non trouvé: {frontend_path}")
        return False

def main():
    """Fonction principale"""
    print("🏦 CHATBOT BANCAIRE - Démarrage")
    print("=" * 50)
    
    # Vérifications préalables
    if not check_dependencies():
        print("\n❌ Impossible de démarrer - dépendances manquantes")
        return 1
    
    if not check_csv_file():
        print("\n❌ Impossible de démarrer - fichier CSV manquant")
        return 1
    
    print("\n✅ Toutes les vérifications sont passées")
    
    # Demander à l'utilisateur ce qu'il veut faire
    print("\n🎯 Que voulez-vous faire ?")
    print("1. Démarrer l'API seulement")
    print("2. Ouvrir le frontend seulement")
    print("3. Démarrer l'API et ouvrir le frontend")
    print("4. Quitter")
    
    while True:
        try:
            choice = input("\nVotre choix (1-4): ").strip()
            
            if choice == "1":
                start_api()
                break
            elif choice == "2":
                open_frontend()
                print("\n💡 Pour tester le frontend, démarrez d'abord l'API avec l'option 1")
                break
            elif choice == "3":
                print("\n⏳ Démarrage en 3 secondes...")
                time.sleep(3)
                open_frontend()
                start_api()
                break
            elif choice == "4":
                print("👋 Au revoir !")
                break
            else:
                print("❌ Choix invalide. Entrez 1, 2, 3 ou 4.")
                
        except KeyboardInterrupt:
            print("\n\n👋 Arrêt demandé par l'utilisateur")
            break
        except Exception as e:
            print(f"❌ Erreur: {e}")
            break
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

