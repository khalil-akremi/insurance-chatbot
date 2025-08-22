#!/usr/bin/env python3
"""
Script de démarrage pour le système ChatBot Bancaire
Initialise tous les composants et démarre l'API
"""
import os
import sys
import subprocess
import time
from pathlib import Path

def print_banner():
    """Affiche la bannière du système"""
    print("""
╔══════════════════════════════════════════════════════════════╗
║                    CHATBOT BANCAIRE                         ║
║                    Système RAG + LLM                        ║
╚══════════════════════════════════════════════════════════════╝
    """)

def check_dependencies():
    """Vérifie les dépendances Python"""
    print("🔍 Vérification des dépendances...")
    
    required_packages = [
        'fastapi', 'uvicorn', 'chromadb',
        'langchain', 'pandas', 'numpy', 'loguru'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
            print(f"  ✅ {package}")
        except ImportError:
            missing_packages.append(package)
            print(f"  ❌ {package} - MANQUANT")
    
    if missing_packages:
        print(f"\n❌ Packages manquants: {', '.join(missing_packages)}")
        print("💡 Installez-les avec: pip install -r requirements-rag.txt")
        return False
    
    print("✅ Toutes les dépendances sont installées")
    return True

def check_ollama():
    """Vérifie si Ollama est installé et en cours d'exécution"""
    print("\n🔍 Vérification d'Ollama...")
    
    try:
        # Vérifier si Ollama est installé
        result = subprocess.run(['ollama', '--version'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"  ✅ Ollama installé: {result.stdout.strip()}")
        else:
            print("  ❌ Ollama installé mais ne répond pas")
            return False
    except FileNotFoundError:
        print("  ❌ Ollama non installé")
        print("  💡 Installez Ollama depuis: https://ollama.ai/")
        return False
    
    # Vérifier si le service Ollama fonctionne
    try:
        result = subprocess.run(['ollama', 'list'], 
                              capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print("  ✅ Service Ollama fonctionnel")
            return True
        else:
            print("  ❌ Service Ollama ne répond pas")
            return False
    except Exception as e:
        print(f"  ❌ Erreur lors de la vérification: {e}")
        return False

def initialize_embeddings():
    """Initialise le système d'embeddings"""
    print("\n🚀 Initialisation du système d'embeddings...")
    
    try:
        # Importer et initialiser le gestionnaire d'embeddings
        sys.path.append('src')
        from rag.embeddings import EmbeddingManager
        
        # Initialiser avec le CSV existant
        csv_path = "src/data/texte_brut.csv"
        if os.path.exists(csv_path):
            manager = EmbeddingManager()
            success = manager.load_from_csv(csv_path)
            
            if success:
                info = manager.get_collection_info()
                print(f"  ✅ Base de données initialisée: {info['total_documents']} documents")
                return True
            else:
                print("  ❌ Erreur lors du chargement des documents")
                return False
        else:
            print(f"  ❌ Fichier CSV non trouvé: {csv_path}")
            return False
            
    except Exception as e:
        print(f"  ❌ Erreur lors de l'initialisation: {e}")
        return False

def start_api():
    """Démarre l'API FastAPI"""
    print("\n🚀 Démarrage de l'API FastAPI...")
    
    try:
        # Changer vers le répertoire de l'API
        api_dir = Path("src/api")
        if not api_dir.exists():
            print("  ❌ Répertoire API non trouvé")
            return False
        
        # Démarrer l'API
        print("  📡 API démarrée sur http://localhost:8000")
        print("  📚 Documentation: http://localhost:8000/docs")
        print("  🔍 Santé: http://localhost:8000/health")
        print("\n  💡 Appuyez sur Ctrl+C pour arrêter l'API")
        
        # Démarrer uvicorn
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ], cwd=api_dir)
        
    except KeyboardInterrupt:
        print("\n\n🛑 Arrêt de l'API...")
        return True
    except Exception as e:
        print(f"  ❌ Erreur lors du démarrage de l'API: {e}")
        return False

def start_frontend():
    """Démarre le frontend React"""
    print("\n🚀 Démarrage du frontend React...")
    
    try:
        frontend_dir = Path("src/frontend")
        if not frontend_dir.exists():
            print("  ❌ Répertoire frontend non trouvé")
            return False
        
        # Vérifier si node_modules existe
        if not (frontend_dir / "node_modules").exists():
            print("  📦 Installation des dépendances npm...")
            subprocess.run(["npm", "install"], cwd=frontend_dir, check=True)
        
        print("  🌐 Frontend démarré sur http://localhost:3000")
        print("  💡 Appuyez sur Ctrl+C pour arrêter le frontend")
        
        # Démarrer React
        subprocess.run(["npm", "start"], cwd=frontend_dir)
        
    except KeyboardInterrupt:
        print("\n\n🛑 Arrêt du frontend...")
        return True
    except Exception as e:
        print(f"  ❌ Erreur lors du démarrage du frontend: {e}")
        return False

def main():
    """Fonction principale"""
    print_banner()
    
    # Vérifications préalables
    if not check_dependencies():
        print("\n❌ Impossible de continuer sans les dépendances")
        return 1
    
    if not check_ollama():
        print("\n⚠️  Ollama n'est pas disponible. Le système fonctionnera en mode limité.")
        print("   Vous pourrez toujours tester l'API mais pas le LLM.")
    
    # Initialisation des embeddings
    if not initialize_embeddings():
        print("\n❌ Impossible d'initialiser le système d'embeddings")
        return 1
    
    print("\n✅ Système initialisé avec succès !")
    
    # Menu de démarrage
    while True:
        print("\n" + "="*60)
        print("🎯 Que souhaitez-vous faire ?")
        print("1. Démarrer l'API FastAPI (Backend)")
        print("2. Démarrer le frontend React")
        print("3. Démarrer les deux (API + Frontend)")
        print("4. Quitter")
        print("="*60)
        
        choice = input("\nVotre choix (1-4): ").strip()
        
        if choice == "1":
            start_api()
        elif choice == "2":
            start_frontend()
        elif choice == "3":
            print("\n🚀 Démarrage des deux composants...")
            print("💡 Ouvrez deux terminaux pour voir les logs séparément")
            
            # Démarrer l'API dans un processus séparé
            api_process = subprocess.Popen([
                sys.executable, "start_system.py", "--api-only"
            ])
            
            # Démarrer le frontend
            start_frontend()
            
            # Arrêter l'API
            api_process.terminate()
            
        elif choice == "4":
            print("\n👋 Au revoir !")
            break
        else:
            print("❌ Choix invalide. Veuillez choisir 1, 2, 3 ou 4.")

if __name__ == "__main__":
    # Vérifier les arguments de ligne de commande
    if "--api-only" in sys.argv:
        # Mode API uniquement
        if initialize_embeddings():
            start_api()
    else:
        # Mode interactif
        main()

