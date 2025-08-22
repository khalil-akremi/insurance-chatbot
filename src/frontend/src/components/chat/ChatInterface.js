import React, { useState, useRef, useEffect } from 'react';
import { Send, Bot, User, MessageCircle, ThumbsUp, ThumbsDown } from 'lucide-react';
import axios from 'axios';
import toast from 'react-hot-toast';

const ChatInterface = () => {
  const [messages, setMessages] = useState([
    {
      id: 1,
      type: 'bot',
      content: 'Bonjour ! Je suis votre assistant bancaire virtuel. Comment puis-je vous aider aujourd\'hui ?',
      timestamp: new Date(),
      sources: [],
      confidence: 1.0
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [chatHistory, setChatHistory] = useState([]);
  
  const messagesEndRef = useRef(null);
  const inputRef = useRef(null);

  // Auto-scroll vers le bas
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Focus sur l'input au chargement
  useEffect(() => {
    inputRef.current?.focus();
  }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!inputMessage.trim() || isLoading) return;

    const userMessage = {
      id: Date.now(),
      type: 'user',
      content: inputMessage.trim(),
      timestamp: new Date()
    };

    // Ajouter le message utilisateur
    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setIsLoading(true);

    try {
      // Envoyer la question à l'API
      const response = await axios.post('/chat/ask', {
        message: userMessage.content
      });

      const botMessage = {
        id: Date.now() + 1,
        type: 'bot',
        content: response.data.response,
        timestamp: new Date(),
        sources: response.data.sources || [],
        confidence: response.data.confidence || 0.0
      };

      // Ajouter la réponse du bot
      setMessages(prev => [...prev, botMessage]);
      
      // Sauvegarder dans l'historique
      setChatHistory(prev => [...prev, {
        question: userMessage.content,
        answer: botMessage.content,
        sources: botMessage.sources,
        confidence: botMessage.confidence,
        timestamp: new Date()
      }]);

    } catch (error) {
      console.error('Erreur lors de l\'envoi du message:', error);
      
      const errorMessage = {
        id: Date.now() + 1,
        type: 'bot',
        content: 'Désolé, une erreur s\'est produite. Veuillez réessayer ou contacter un conseiller.',
        timestamp: new Date(),
        sources: [],
        confidence: 0.0,
        isError: true
      };
      
      setMessages(prev => [...prev, errorMessage]);
      toast.error('Erreur de communication avec le chatbot');
    } finally {
      setIsLoading(false);
    }
  };

  const handleFeedback = async (messageId, rating) => {
    try {
      await axios.post('/feedback/submit', {
        message_id: messageId.toString(),
        rating: rating
      });
      
      toast.success(rating === 1 ? 'Merci pour votre retour positif !' : 'Merci pour votre retour !');
      
      // Mettre à jour le message avec le feedback
      setMessages(prev => prev.map(msg => 
        msg.id === messageId 
          ? { ...msg, feedback: rating }
          : msg
      ));
      
    } catch (error) {
      console.error('Erreur lors de l\'envoi du feedback:', error);
      toast.error('Erreur lors de l\'envoi du feedback');
    }
  };

  const formatTime = (timestamp) => {
    return timestamp.toLocaleTimeString('fr-FR', { 
      hour: '2-digit', 
      minute: '2-digit' 
    });
  };

  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return 'text-green-600';
    if (confidence >= 0.6) return 'text-yellow-600';
    return 'text-red-600';
  };

  const getConfidenceText = (confidence) => {
    if (confidence >= 0.8) return 'Très confiant';
    if (confidence >= 0.6) return 'Confiant';
    return 'Peu confiant';
  };

  return (
    <div className="max-w-4xl mx-auto">
      {/* En-tête */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 p-6 mb-6">
        <div className="flex items-center space-x-3">
          <div className="bg-blue-600 p-3 rounded-full">
            <MessageCircle className="h-6 w-6 text-white" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-gray-900">Assistant Bancaire</h1>
            <p className="text-gray-600">Posez vos questions sur nos produits et services</p>
          </div>
        </div>
      </div>

      {/* Zone de chat */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200 overflow-hidden">
        {/* Messages */}
        <div className="h-96 overflow-y-auto p-6 space-y-4">
          {messages.map((message) => (
            <div
              key={message.id}
              className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
            >
              <div
                className={`flex items-start space-x-3 max-w-3xl ${
                  message.type === 'user' ? 'flex-row-reverse space-x-reverse' : ''
                }`}
              >
                {/* Avatar */}
                <div
                  className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                    message.type === 'user'
                      ? 'bg-blue-600'
                      : message.isError
                      ? 'bg-red-600'
                      : 'bg-green-600'
                  }`}
                >
                  {message.type === 'user' ? (
                    <User className="h-4 w-4 text-white" />
                  ) : (
                    <Bot className="h-4 w-4 text-white" />
                  )}
                </div>

                {/* Contenu du message */}
                <div
                  className={`rounded-lg px-4 py-3 ${
                    message.type === 'user'
                      ? 'bg-blue-600 text-white'
                      : message.isError
                      ? 'bg-red-50 text-red-800 border border-red-200'
                      : 'bg-gray-100 text-gray-900'
                  }`}
                >
                  <p className="text-sm whitespace-pre-wrap">{message.content}</p>
                  
                  {/* Métadonnées du message bot */}
                  {message.type === 'bot' && !message.isError && (
                    <div className="mt-3 space-y-2">
                      {/* Score de confiance */}
                      <div className="flex items-center space-x-2 text-xs">
                        <span className="text-gray-500">Confiance:</span>
                        <span className={getConfidenceColor(message.confidence)}>
                          {getConfidenceText(message.confidence)}
                        </span>
                        <span className="text-gray-400">
                          ({(message.confidence * 100).toFixed(0)}%)
                        </span>
                      </div>

                      {/* Sources */}
                      {message.sources && message.sources.length > 0 && (
                        <div className="text-xs">
                          <span className="text-gray-500">Sources:</span>
                          <div className="mt-1 space-y-1">
                            {message.sources.map((source, index) => (
                              <div key={index} className="text-blue-600 bg-blue-50 px-2 py-1 rounded">
                                {source.source} ({source.category})
                              </div>
                            ))}
                          </div>
                        </div>
                      )}

                      {/* Feedback */}
                      {!message.feedback && (
                        <div className="flex items-center space-x-2 pt-2">
                          <span className="text-xs text-gray-500">Cette réponse vous a-t-elle aidé ?</span>
                          <button
                            onClick={() => handleFeedback(message.id, 1)}
                            className="p-1 hover:bg-green-100 rounded transition-colors"
                            title="Réponse utile"
                          >
                            <ThumbsUp className="h-4 w-4 text-green-600" />
                          </button>
                          <button
                            onClick={() => handleFeedback(message.id, 0)}
                            className="p-1 hover:bg-red-100 rounded transition-colors"
                            title="Réponse inutile"
                          >
                            <ThumbsDown className="h-4 w-4 text-red-600" />
                          </button>
                        </div>
                      )}

                      {/* Feedback envoyé */}
                      {message.feedback !== undefined && (
                        <div className="text-xs text-gray-500 pt-2">
                          {message.feedback === 1 ? '✅ Merci pour votre retour !' : '📝 Merci pour votre retour !'}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              </div>

              {/* Timestamp */}
              <div className="text-xs text-gray-400 mt-1 ml-2">
                {formatTime(message.timestamp)}
              </div>
            </div>
          ))}

          {/* Indicateur de chargement */}
          {isLoading && (
            <div className="flex justify-start">
              <div className="flex items-start space-x-3">
                <div className="flex-shrink-0 w-8 h-8 rounded-full bg-green-600 flex items-center justify-center">
                  <Bot className="h-4 w-4 text-white" />
                </div>
                <div className="bg-gray-100 rounded-lg px-4 py-3">
                  <div className="flex space-x-1">
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.1s' }}></div>
                    <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                  </div>
                </div>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>

        {/* Zone de saisie */}
        <div className="border-t border-gray-200 p-4">
          <form onSubmit={handleSubmit} className="flex space-x-3">
            <input
              ref={inputRef}
              type="text"
              value={inputMessage}
              onChange={(e) => setInputMessage(e.target.value)}
              placeholder="Posez votre question..."
              className="flex-1 border border-gray-300 rounded-lg px-4 py-2 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
              disabled={isLoading}
            />
            <button
              type="submit"
              disabled={!inputMessage.trim() || isLoading}
              className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
            >
              <Send className="h-4 w-4" />
            </button>
          </form>
        </div>
      </div>

      {/* Suggestions de questions */}
      <div className="mt-6 bg-white rounded-lg shadow-sm border border-gray-200 p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Questions fréquentes</h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
          {[
            "Quels sont vos produits d'assurance vie ?",
            "Comment fonctionne l'assurance santé ?",
            "Quelles sont les garanties de l'assurance auto ?",
            "Comment calculer ma prime d'assurance ?"
          ].map((question, index) => (
            <button
              key={index}
              onClick={() => setInputMessage(question)}
              className="text-left p-3 text-sm text-gray-700 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors border border-gray-200"
            >
              {question}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
};

export default ChatInterface;

