import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor to add auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor to handle errors
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

// API methods
export const callLogsAPI = {
  getAll: (params = {}) => api.get('/call-logs', { params }),
  getById: (id) => api.get(`/call-logs/${id}`),
  getTranscriptions: (id) => api.get(`/call-logs/${id}/transcriptions`),
  getStats: () => api.get('/call-logs/stats/summary'),
  search: (term) => api.get(`/call-logs/search/${term}`),
}

export const authAPI = {
  login: (credentials) => api.post('/token', credentials),
}

export default api