import api from './api'

export const categoryService = {
  // Get all categories
  getAll: async () => {
    const response = await api.get('/recipes/categories/')
    return response.data
  },

  // Get all tags
  getTags: async () => {
    const response = await api.get('/recipes/tags/')
    return response.data
  },

  // Get category by slug
  getBySlug: async (slug) => {
    const response = await api.get(`/recipes/categories/${slug}/`)
    return response.data
  },
}

export default categoryService
