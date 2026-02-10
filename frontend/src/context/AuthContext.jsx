import { createContext, useState, useEffect, useContext } from 'react'
import authService from '../services/auth'
import toast from 'react-hot-toast'

const AuthContext = createContext(null)

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)
  const [isAuthenticated, setIsAuthenticated] = useState(false)

  useEffect(() => {
    // Check if user is logged in on mount
    const initAuth = async () => {
      const token = authService.getAccessToken()
      
      if (token) {
        try {
          const userData = await authService.getCurrentUser()
          setUser(userData)
          setIsAuthenticated(true)
        } catch (error) {
          console.error('Failed to fetch user:', error)
          authService.logout()
          setUser(null)
          setIsAuthenticated(false)
        }
      }
      
      setLoading(false)
    }

    initAuth()
  }, [])

  const login = async (credentials) => {
    try {
      await authService.login(credentials)
      const userData = await authService.getCurrentUser()
      setUser(userData)
      setIsAuthenticated(true)
      toast.success('Welcome back!')
      return { success: true }
    } catch (error) {
      console.error('Login failed:', error)
      const message = error.response?.data?.detail || 'Login failed. Please check your credentials.'
      toast.error(message)
      return { success: false, error: message }
    }
  }

  const register = async (userData) => {
    try {
      await authService.register(userData)
      // Auto-login after registration
      await login({
        email: userData.email,
        password: userData.password,
      })
      toast.success('Account created successfully!')
      return { success: true }
    } catch (error) {
      console.error('Registration failed:', error)
      let message = 'Registration failed. Please try again.'
      
      if (error.response?.data) {
        const errors = error.response.data
        if (typeof errors === 'object') {
          // Get first error message
          const firstKey = Object.keys(errors)[0]
          if (Array.isArray(errors[firstKey])) {
            message = errors[firstKey][0]
          } else {
            message = errors[firstKey]
          }
        }
      }
      
      toast.error(message)
      return { success: false, error: message }
    }
  }

  const logout = () => {
    authService.logout()
    setUser(null)
    setIsAuthenticated(false)
    toast.success('Logged out successfully')
  }

  const updateProfile = async (profileData) => {
    try {
      const updatedUser = await authService.updateProfile(profileData)
      setUser(updatedUser)
      toast.success('Profile updated successfully!')
      return { success: true, data: updatedUser }
    } catch (error) {
      console.error('Profile update failed:', error)
      const message = error.response?.data?.detail || 'Failed to update profile'
      toast.error(message)
      return { success: false, error: message }
    }
  }

  const value = {
    user,
    loading,
    isAuthenticated,
    login,
    register,
    logout,
    updateProfile,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}

export default AuthContext
