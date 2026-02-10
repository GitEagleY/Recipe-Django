import api from './api'

export const userService = {
  // Get user profile by username
  getByUsername: async (username) => {
    const response = await api.get(`/auth/users/${username}/`)
    return response.data
  },

  // Get current user profile
  getProfile: async () => {
    const response = await api.get('/auth/profile/')
    return response.data
  },

  // Update current user profile
  updateProfile: async (profileData) => {
    let data = profileData
    let headers = {}

    // Handle avatar upload
    if (profileData.avatar instanceof File) {
      const formData = new FormData()
      Object.keys(profileData).forEach(key => {
        if (profileData[key] !== null && profileData[key] !== undefined) {
          formData.append(key, profileData[key])
        }
      })
      data = formData
      headers = { 'Content-Type': 'multipart/form-data' }
    }

    const response = await api.patch('/auth/profile/', data, { headers })
    return response.data
  },
}

export default userService
