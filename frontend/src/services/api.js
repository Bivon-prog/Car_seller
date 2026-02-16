/**
 * API service for communicating with Django backend.
 * Handles all HTTP requests with proper error handling.
 */
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000, // 10 second timeout
});

// Request interceptor to add JWT token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    // Handle 401 errors (token expired)
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem('refresh_token');
        const response = await axios.post(`${API_BASE_URL}/token/refresh/`, {
          refresh: refreshToken,
        });

        const { access } = response.data;
        localStorage.setItem('access_token', access);

        originalRequest.headers.Authorization = `Bearer ${access}`;
        return apiClient(originalRequest);
      } catch (refreshError) {
        // Refresh failed, logout user
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

/**
 * Car API endpoints
 */
export const carAPI = {
  /**
   * Fetch all cars with optional filters
   * @param {Object} params - Query parameters (make, price_min, price_max)
   * @returns {Promise} Array of car objects
   */
  getCars: async (params = {}) => {
    try {
      const response = await apiClient.get('/cars/', { params });
      return response.data;
    } catch (error) {
      console.error('Error fetching cars:', error);
      throw error;
    }
  },

  /**
   * Fetch a single car by VIN
   * @param {string} vin - Vehicle Identification Number
   * @returns {Promise} Car object
   */
  getCarByVin: async (vin) => {
    try {
      const response = await apiClient.get(`/cars/${vin}/`);
      return response.data;
    } catch (error) {
      console.error(`Error fetching car ${vin}:`, error);
      throw error;
    }
  },

  /**
   * Create a new car listing
   * @param {Object} carData - Car details
   * @returns {Promise} Created car object
   */
  createCar: async (carData) => {
    try {
      const response = await apiClient.post('/cars/', carData);
      return response.data;
    } catch (error) {
      console.error('Error creating car:', error);
      throw error;
    }
  },

  /**
   * Update an existing car
   * @param {string} vin - Vehicle Identification Number
   * @param {Object} carData - Updated car details
   * @returns {Promise} Updated car object
   */
  updateCar: async (vin, carData) => {
    try {
      const response = await apiClient.put(`/cars/${vin}/`, carData);
      return response.data;
    } catch (error) {
      console.error(`Error updating car ${vin}:`, error);
      throw error;
    }
  },

  /**
   * Delete a car listing
   * @param {string} vin - Vehicle Identification Number
   * @returns {Promise}
   */
  deleteCar: async (vin) => {
    try {
      const response = await apiClient.delete(`/cars/${vin}/`);
      return response.data;
    } catch (error) {
      console.error(`Error deleting car ${vin}:`, error);
      throw error;
    }
  },
};

/**
 * Authentication API endpoints
 */
export const authAPI = {
  /**
   * Login user and obtain JWT tokens
   * @param {string} email - User email
   * @param {string} password - User password
   * @returns {Promise} Token object
   */
  login: async (email, password) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/users/login/`, {
        email,
        password,
      });
      
      const { access, refresh, user } = response.data;
      localStorage.setItem('access_token', access);
      localStorage.setItem('refresh_token', refresh);
      
      return response.data;
    } catch (error) {
      console.error('Login error:', error);
      throw error;
    }
  },

  /**
   * Register a new user
   * @param {Object} userData - User registration data
   * @returns {Promise} User object
   */
  register: async (userData) => {
    try {
      const response = await axios.post(`${API_BASE_URL}/users/register/`, userData);
      
      // Store tokens if returned (auto-login after registration)
      const { access, refresh } = response.data;
      if (access && refresh) {
        localStorage.setItem('access_token', access);
        localStorage.setItem('refresh_token', refresh);
      }
      
      return response.data;
    } catch (error) {
      console.error('Registration error:', error);
      throw error;
    }
  },

  /**
   * Logout user
   */
  logout: () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
  },

  /**
   * Check if user is authenticated
   * @returns {boolean}
   */
  isAuthenticated: () => {
    return !!localStorage.getItem('access_token');
  },
};

export default apiClient;
