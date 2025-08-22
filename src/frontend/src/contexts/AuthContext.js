import React, { createContext, useContext, useState, useEffect } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

// Créer le contexte d'authentification
const AuthContext = createContext();

// Hook personnalisé pour utiliser le contexte
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth doit être utilisé dans un AuthProvider');
  }
  return context;
};

// Provider du contexte d'authentification
export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [loading, setLoading] = useState(true);
  const [token, setToken] = useState(localStorage.getItem('token'));

  // Configuration des intercepteurs axios
  useEffect(() => {
    // Intercepteur pour ajouter le token aux requêtes
    const requestInterceptor = axios.interceptors.request.use(
      (config) => {
        if (token) {
          config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
      },
      (error) => {
        return Promise.reject(error);
      }
    );

    // Intercepteur pour gérer les erreurs d'authentification
    const responseInterceptor = axios.interceptors.response.use(
      (response) => response,
      (error) => {
        if (error.response?.status === 401) {
          // Token expiré ou invalide
          logout();
          toast.error('Session expirée. Veuillez vous reconnecter.');
        }
        return Promise.reject(error);
      }
    );

    // Nettoyage des intercepteurs
    return () => {
      axios.interceptors.request.eject(requestInterceptor);
      axios.interceptors.response.eject(responseInterceptor);
    };
  }, [token]);

  // Vérifier l'authentification au chargement
  useEffect(() => {
    const checkAuth = async () => {
      if (token) {
        try {
          const response = await axios.get('/auth/me');
          setUser(response.data);
          setIsAuthenticated(true);
        } catch (error) {
          console.error('Erreur de vérification d\'authentification:', error);
          localStorage.removeItem('token');
          setToken(null);
        }
      }
      setLoading(false);
    };

    checkAuth();
  }, [token]);

  // Fonction de connexion
  const login = async (email, password) => {
    try {
      setLoading(true);
      const response = await axios.post('/auth/login', { email, password });
      
      const { access_token } = response.data;
      
      // Sauvegarder le token
      localStorage.setItem('token', access_token);
      setToken(access_token);
      
      // Récupérer les informations utilisateur
      const userResponse = await axios.get('/auth/me');
      setUser(userResponse.data);
      setIsAuthenticated(true);
      
      toast.success('Connexion réussie !');
      return true;
      
    } catch (error) {
      console.error('Erreur de connexion:', error);
      const errorMessage = error.response?.data?.detail || 'Erreur de connexion';
      toast.error(errorMessage);
      return false;
    } finally {
      setLoading(false);
    }
  };

  // Fonction d'inscription
  const register = async (userData) => {
    try {
      setLoading(true);
      const response = await axios.post('/auth/register', userData);
      
      toast.success('Inscription réussie ! Vous pouvez maintenant vous connecter.');
      return true;
      
    } catch (error) {
      console.error('Erreur d\'inscription:', error);
      const errorMessage = error.response?.data?.detail || 'Erreur d\'inscription';
      toast.error(errorMessage);
      return false;
    } finally {
      setLoading(false);
    }
  };

  // Fonction de déconnexion
  const logout = () => {
    localStorage.removeItem('token');
    setToken(null);
    setUser(null);
    setIsAuthenticated(false);
    toast.success('Déconnexion réussie');
  };

  // Fonction de mise à jour du profil utilisateur
  const updateUser = (newUserData) => {
    setUser(prevUser => ({ ...prevUser, ...newUserData }));
  };

  // Valeur du contexte
  const value = {
    user,
    isAuthenticated,
    loading,
    token,
    login,
    register,
    logout,
    updateUser
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

