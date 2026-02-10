import api from './api'

export const authService = {
  // Register a new user
  register: async (userData) => {
    const response = await api.post('/auth/users/', userData)
    return response.data
  },

  // Login
  login: async (credentials) => {
    const response = await api.post('/auth/token/', credentials)
    const { access, refresh } = response.data
    
    // Store tokens
    localStorage.setItem('access_token', access)
    localStorage.setItem('refresh_token', refresh)
    
    return response.data
  },

  // Logout
  logout: () => {
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
  },

  // Get current user
  getCurrentUser: async () => {
    const response = await api.get('/auth/me/')
    return response.data
  },

  // Update user profile
  updateProfile: async (profileData) => {
    const response = await api.patch('/auth/profile/', profileData)
    return response.data
  },

  // Check if user is authenticated
  isAuthenticated: () => {
    const token = localStorage.getItem('access_token')
    return !!token
  },

  // Get access token
  getAccessToken: () => {
    return localStorage.getItem('access_token')
  },

  // Refresh token
  refreshToken: async () => {
    const refreshToken = localStorage.getItem('refresh_token')
    const response = await api.post('/auth/token/refresh/', {
      refresh: refreshToken,
    })
    const { access } = response.data
    localStorage.setItem('access_token', access)
    return access
  },

  // Password reset request
  requestPasswordReset: async (email) => {
    const response = await api.post('/auth/users/reset_password/', { email })
    return response.data
  },

  // Password reset confirm
  confirmPasswordReset: async (uid, token, newPassword) => {
    const response = await api.post('/auth/users/reset_password_confirm/', {
      uid,
      token,
      new_password: newPassword,
    })
    return response.data
  },

  // Change password
  changePassword: async (currentPassword, newPassword) => {
    const response = await api.post('/auth/users/set_password/', {
      current_password: currentPassword,
      new_password: newPassword,
    })
    return response.data
  },
}

export default authService
