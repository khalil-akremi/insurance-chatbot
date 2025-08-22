#!/usr/bin/env python3
"""
API simple pour connecter le frontend HTML au backend RAG
"""
import os
import sys
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import uvicorn

# Ajouter le chemin src au PYTHONPATH
sys.path.append(str(Path(__file__).parent / "src"))

# Modèles Pydantic
class ChatRequest(BaseModel):
    message: str
    user_id: str = "default"

class ChatResponse(BaseModel):
    response: str
    sources: List[Dict[str, Any]] = []
    confidence: float = 0.0

class HealthResponse(BaseModel):
    status: str
    message: str

# Initialiser FastAPI
app = FastAPI(
    title="ChatBot Bancaire API",
    description="API simple pour le système RAG bancaire",
    version="1.0.0"
)

# Configuration CORS pour permettre les requêtes depuis le frontend HTML
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # En production, spécifiez les domaines autorisés
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Variables globales pour le système RAG
embedding_manager = None
llm_manager = None

@app.on_event("startup")
async def startup_event():
    """Initialise le système au démarrage"""
    global embedding_manager, llm_manager
    
    try:
        print("🚀 Initialisation du système RAG...")
        
        # Initialiser le système d'embeddings
        from rag.embeddings import EmbeddingManager
        embedding_manager = EmbeddingManager()
        
        # Charger les documents depuis le CSV
        csv_path = "src/data/texte_brut.csv"
        if os.path.exists(csv_path):
            success = embedding_manager.load_from_csv(csv_path)
            if success:
                info = embedding_manager.get_collection_info()
                print(f"✅ Documents chargés: {info}")
            else:
                print("❌ Erreur lors du chargement des documents")
        else:
            print(f"❌ Fichier CSV non trouvé: {csv_path}")
            
        print("✅ Système RAG initialisé avec succès !")
        
    except Exception as e:
        print(f"❌ Erreur lors de l'initialisation: {e}")
        embedding_manager = None

@app.get("/", response_model=HealthResponse)
async def root():
    """Point d'entrée principal"""
    return HealthResponse(
        status="success",
        message="ChatBot Bancaire API - Système RAG"
    )

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Vérification de l'état de l'API"""
    if embedding_manager is None:
        raise HTTPException(status_code=503, detail="Système RAG non initialisé")
    
    return HealthResponse(
        status="healthy",
        message="Système RAG opérationnel"
    )

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Endpoint principal pour le chat
    
    Args:
        request: Requête contenant le message de l'utilisateur
        
    Returns:
        Réponse du chatbot avec sources et niveau de confiance
    """
    if embedding_manager is None:
        raise HTTPException(status_code=503, detail="Système RAG non initialisé")
    
    try:
        message = request.message.strip()
        if not message:
            raise HTTPException(status_code=400, detail="Message vide")
        
        print(f"🔍 Question reçue: {message}")
        
        # Rechercher des documents similaires
        results = embedding_manager.search_similar(message, n_results=3)
        
        if not results:
            return ChatResponse(
                response="Je n'ai pas trouvé d'informations pertinentes pour votre question. Pouvez-vous reformuler ou poser une question plus spécifique ?",
                sources=[],
                confidence=0.0
            )
        
        # Construire la réponse basée sur les résultats
        response = generate_response_from_results(message, results)
        
        # Calculer le niveau de confiance (basé sur la distance)
        confidence = calculate_confidence(results)
        
        # Préparer les sources
        sources = prepare_sources(results)
        
        print(f"✅ Réponse générée avec confiance: {confidence:.2f}")
        
        return ChatResponse(
            response=response,
            sources=sources,
            confidence=confidence
        )
        
    except Exception as e:
        print(f"❌ Erreur lors du traitement: {e}")
        raise HTTPException(status_code=500, detail=f"Erreur interne: {str(e)}")

def generate_response_from_results(question: str, results: List[Dict[str, Any]]) -> str:
    """Génère une réponse basée sur les résultats de recherche"""
    
    # Extraire les informations des résultats
    context_parts = []
    for result in results:
        text = result.get('text', '')
        metadata = result.get('metadata', {})
        source_file = metadata.get('source_file', 'Document')
        category = metadata.get('category', 'Général')
        
        # Limiter la longueur du contexte
        if len(text) > 200:
            text = text[:200] + "..."
        
        context_parts.append(f"📄 {source_file} ({category}): {text}")
    
    # Construire la réponse
    response = f"Voici ce que j'ai trouvé pour votre question sur '{question}':\n\n"
    response += "\n".join(context_parts)
    response += "\n\n💡 Ces informations proviennent de nos documents officiels. Pour plus de détails, n'hésitez pas à me poser des questions plus spécifiques."
    
    return response

def calculate_confidence(results: List[Dict[str, Any]]) -> float:
    """Calcule le niveau de confiance basé sur les distances"""
    if not results:
        return 0.0
    
    # Convertir les distances en scores de confiance (0-1)
    # Plus la distance est faible, plus la confiance est élevée
    distances = [result.get('distance', 1.0) for result in results]
    avg_distance = sum(distances) / len(distances)
    
    # Normaliser entre 0 et 1 (distance 0 = confiance 1, distance 1 = confiance 0)
    confidence = max(0.0, min(1.0, 1.0 - avg_distance))
    
    return confidence

def prepare_sources(results: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Prépare les informations sur les sources"""
    sources = []
    
    for result in results:
        metadata = result.get('metadata', {})
        source = {
            'file': metadata.get('source_file', 'Document'),
            'category': metadata.get('category', 'Général'),
            'subcategory': metadata.get('subcategory', ''),
            'relevance': 1.0 - result.get('distance', 1.0)  # Convertir distance en pertinence
        }
        sources.append(source)
    
    return sources

@app.get("/suggestions")
async def get_suggestions():
    """Retourne des suggestions de questions"""
    suggestions = [
        "Quels sont vos produits d'assurance vie ?",
        "Comment fonctionne l'assurance santé ?",
        "Quelles sont les garanties auto ?",
        "Comment faire un devis ?",
        "Quels sont les délais de carence ?",
        "Comment déclarer un sinistre ?",
        "Quelles sont les exclusions de garantie ?",
        "Comment résilier un contrat ?"
    ]
    return {"suggestions": suggestions}

if __name__ == "__main__":
    print("🚀 Démarrage de l'API ChatBot Bancaire...")
    print("📱 Frontend disponible sur: http://localhost:8000")
    print("🔌 API disponible sur: http://localhost:8000/docs")
    
    uvicorn.run(
        "api_simple:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

