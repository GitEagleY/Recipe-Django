import api, { createFormData } from './api'

export const recipeService = {
  // Get all recipes with filters and pagination
  getAll: async (params = {}) => {
    const response = await api.get('/recipes/', { params })
    return response.data
  },

  // Get a single recipe by slug
  getBySlug: async (slug) => {
    const response = await api.get(`/recipes/${slug}/`)
    return response.data
  },

  // Create a new recipe
  create: async (recipeData) => {
    // Handle file upload if featured_image is present
    let data = recipeData
    let headers = {}

    if (recipeData.featured_image instanceof File) {
      data = createFormData(recipeData)
      headers = { 'Content-Type': 'multipart/form-data' }
    } else {
      // Send as JSON
      data = {
        ...recipeData,
        ingredients: recipeData.ingredients || [],
        steps: recipeData.steps || [],
        tag_ids: recipeData.tag_ids || [],
      }
    }

    const response = await api.post('/recipes/', data, { headers })
    return response.data
  },

  // Update a recipe
  update: async (slug, recipeData) => {
    let data = recipeData
    let headers = {}

    if (recipeData.featured_image instanceof File) {
      data = createFormData(recipeData)
      headers = { 'Content-Type': 'multipart/form-data' }
    }

    const response = await api.patch(`/recipes/${slug}/`, data, { headers })
    return response.data
  },

  // Delete a recipe
  delete: async (slug) => {
    const response = await api.delete(`/recipes/${slug}/`)
    return response.data
  },

  // Rate a recipe
  rate: async (slug, ratingData) => {
    const response = await api.post(`/recipes/${slug}/rate/`, ratingData)
    return response.data
  },

  // Toggle favorite
  toggleFavorite: async (slug) => {
    const response = await api.post(`/recipes/${slug}/favorite/`)
    return response.data
  },

  // Get popular recipes
  getPopular: async () => {
    const response = await api.get('/recipes/popular/')
    return response.data
  },

  // Get trending recipes
  getTrending: async () => {
    const response = await api.get('/recipes/trending/')
    return response.data
  },

  // Get user's recipes
  getMyRecipes: async (params = {}) => {
    const response = await api.get('/recipes/my-recipes/', { params })
    return response.data
  },

  // Get user's favorite recipes
  getFavorites: async (params = {}) => {
    const response = await api.get('/recipes/favorites/', { params })
    return response.data
  },

  // Search recipes
  search: async (searchQuery, params = {}) => {
    const response = await api.get('/recipes/search/', {
      params: {
        search: searchQuery,
        ...params,
      },
    })
    return response.data
  },

  // Get recipes by category
  getByCategory: async (categorySlug, params = {}) => {
    const response = await api.get(`/recipes/categories/${categorySlug}/`, { params })
    return response.data
  },
}

export default recipeService
