import { format, formatDistanceToNow } from 'date-fns'
import { MEDIA_URL } from './constants'

export const formatDate = (date) => {
  if (!date) return ''
  return format(new Date(date), 'MMM dd, yyyy')
}

export const formatDateTime = (date) => {
  if (!date) return ''
  return format(new Date(date), 'MMM dd, yyyy HH:mm')
}

export const formatRelativeTime = (date) => {
  if (!date) return ''
  return formatDistanceToNow(new Date(date), { addSuffix: true })
}

export const formatTime = (minutes) => {
  if (minutes < 60) {
    return `${minutes} min`
  }
  const hours = Math.floor(minutes / 60)
  const mins = minutes % 60
  return mins > 0 ? `${hours}h ${mins}m` : `${hours}h`
}

export const getMediaUrl = (path) => {
  if (!path) return null
  if (path.startsWith('http')) return path
  return `${MEDIA_URL}${path}`
}

export const truncateText = (text, maxLength = 100) => {
  if (!text || text.length <= maxLength) return text
  return text.substring(0, maxLength).trim() + '...'
}

export const slugify = (text) => {
  return text
    .toString()
    .toLowerCase()
    .trim()
    .replace(/\s+/g, '-')
    .replace(/[^\w\-]+/g, '')
    .replace(/\-\-+/g, '-')
}

export const scaleIngredient = (amount, fromServings, toServings) => {
  const numAmount = parseFloat(amount)
  if (isNaN(numAmount)) return amount
  
  const scaled = (numAmount * toServings) / fromServings
  
  // Round to 2 decimal places and remove trailing zeros
  return parseFloat(scaled.toFixed(2))
}

export const getDifficultyColor = (difficulty) => {
  const colors = {
    easy: 'bg-green-100 text-green-800',
    medium: 'bg-yellow-100 text-yellow-800',
    hard: 'bg-red-100 text-red-800',
  }
  return colors[difficulty] || colors.medium
}

export const getRatingColor = (rating) => {
  if (rating >= 4.5) return 'text-green-500'
  if (rating >= 3.5) return 'text-yellow-500'
  if (rating >= 2.5) return 'text-orange-500'
  return 'text-red-500'
}

export const debounce = (func, wait) => {
  let timeout
  return function executedFunction(...args) {
    const later = () => {
      clearTimeout(timeout)
      func(...args)
    }
    clearTimeout(timeout)
    timeout = setTimeout(later, wait)
  }
}

export const getErrorMessage = (error) => {
  if (error.response) {
    // Server responded with error
    if (error.response.data) {
      if (typeof error.response.data === 'string') {
        return error.response.data
      }
      if (error.response.data.detail) {
        return error.response.data.detail
      }
      if (error.response.data.message) {
        return error.response.data.message
      }
      // Return first error from field errors
      const firstKey = Object.keys(error.response.data)[0]
      if (firstKey && Array.isArray(error.response.data[firstKey])) {
        return error.response.data[firstKey][0]
      }
    }
    return `Error: ${error.response.status}`
  } else if (error.request) {
    return 'Network error. Please check your connection.'
  }
  return error.message || 'An unexpected error occurred'
}

export const copyToClipboard = async (text) => {
  try {
    await navigator.clipboard.writeText(text)
    return true
  } catch (err) {
    console.error('Failed to copy:', err)
    return false
  }
}

export const shareRecipe = async (recipe) => {
  const shareData = {
    title: recipe.title,
    text: recipe.description,
    url: window.location.href,
  }

  try {
    if (navigator.share) {
      await navigator.share(shareData)
      return true
    } else {
      // Fallback to copy URL
      await copyToClipboard(window.location.href)
      return true
    }
  } catch (err) {
    console.error('Error sharing:', err)
    return false
  }
}
