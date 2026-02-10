export const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'
export const MEDIA_URL = import.meta.env.VITE_MEDIA_URL || 'http://localhost:8000'

export const DIFFICULTY_LEVELS = {
  easy: { label: 'Easy', color: 'green' },
  medium: { label: 'Medium', color: 'yellow' },
  hard: { label: 'Hard', color: 'red' },
}

export const DIFFICULTY_OPTIONS = [
  { value: 'easy', label: 'Easy' },
  { value: 'medium', label: 'Medium' },
  { value: 'hard', label: 'Hard' },
]

export const SORT_OPTIONS = [
  { value: '-created_at', label: 'Newest First' },
  { value: 'created_at', label: 'Oldest First' },
  { value: '-views_count', label: 'Most Popular' },
  { value: 'prep_time', label: 'Quickest Prep' },
  { value: 'cook_time', label: 'Quickest Cook' },
  { value: 'title', label: 'A-Z' },
  { value: '-title', label: 'Z-A' },
]

export const TIME_RANGES = [
  { value: '0-15', label: 'Under 15 minutes' },
  { value: '15-30', label: '15-30 minutes' },
  { value: '30-60', label: '30-60 minutes' },
  { value: '60+', label: 'Over 1 hour' },
]

export const SERVING_SIZES = [1, 2, 4, 6, 8, 12]

export const ROUTES = {
  HOME: '/',
  RECIPES: '/recipes',
  RECIPE_DETAIL: '/recipes/:slug',
  RECIPE_CREATE: '/recipes/create',
  RECIPE_EDIT: '/recipes/:slug/edit',
  CATEGORY: '/categories/:slug',
  PROFILE: '/profile',
  MY_RECIPES: '/my-recipes',
  FAVORITES: '/favorites',
  LOGIN: '/login',
  REGISTER: '/register',
  ABOUT: '/about',
  CONTACT: '/contact',
}
