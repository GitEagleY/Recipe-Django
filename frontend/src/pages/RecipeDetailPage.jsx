import { useState, useEffect } from 'react'
import { useParams, useNavigate, Link } from 'react-router-dom'
import { motion } from 'framer-motion'
import recipeService from '../services/recipes'
import { useAuth } from '../context/AuthContext'
import LoadingSpinner from '../components/common/LoadingSpinner'
import ErrorMessage from '../components/common/ErrorMessage'
import { formatTime, formatRelativeTime, getMediaUrl } from '../utils/helpers'
import { HeartIcon, ClockIcon, UserIcon, StarIcon } from '@heroicons/react/24/outline'
import { HeartIcon as HeartSolidIcon } from '@heroicons/react/24/solid'
import toast from 'react-hot-toast'

const RecipeDetailPage = () => {
  const { slug } = useParams()
  const navigate = useNavigate()
  const { user, isAuthenticated } = useAuth()
  const [recipe, setRecipe] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [servings, setServings] = useState(4)

  useEffect(() => {
    loadRecipe()
  }, [slug])

  const loadRecipe = async () => {
    try {
      setLoading(true)
      setError(null)
      const data = await recipeService.getBySlug(slug)
      setRecipe(data)
      setServings(data.servings)
    } catch (err) {
      setError('Failed to load recipe. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleFavorite = async () => {
    if (!isAuthenticated) {
      toast.error('Please login to favorite recipes')
      navigate('/login')
      return
    }

    try {
      await recipeService.toggleFavorite(slug)
      setRecipe({ ...recipe, is_favorited: !recipe.is_favorited })
      toast.success(recipe.is_favorited ? 'Removed from favorites' : 'Added to favorites')
    } catch (err) {
      toast.error('Failed to update favorite')
    }
  }

  const scaleIngredient = (amount, originalServings, newServings) => {
    const num = parseFloat(amount)
    if (isNaN(num)) return amount
    return ((num * newServings) / originalServings).toFixed(2).replace(/\.?0+$/, '')
  }

  if (loading) {
    return <LoadingSpinner className="py-20" />
  }

  if (error) {
    return (
      <div className="container-custom py-20">
        <ErrorMessage message={error} onRetry={loadRecipe} />
      </div>
    )
  }

  if (!recipe) {
    return (
      <div className="container-custom py-20 text-center">
        <p className="text-gray-600">Recipe not found</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Hero Image */}
      {recipe.featured_image && (
        <div className="w-full h-96 overflow-hidden">
          <img
            src={getMediaUrl(recipe.featured_image)}
            alt={recipe.title}
            className="w-full h-full object-cover"
          />
        </div>
      )}

      <div className="container-custom py-8">
        <div className="max-w-4xl mx-auto">
          {/* Header */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white rounded-lg shadow-md p-6 mb-6"
          >
            <div className="flex items-start justify-between mb-4">
              <div className="flex-1">
                <h1 className="text-4xl font-bold text-gray-900 mb-2">{recipe.title}</h1>
                <p className="text-gray-600 text-lg">{recipe.description}</p>
              </div>
              <button
                onClick={handleFavorite}
                className="ml-4 p-2 hover:bg-gray-100 rounded-full transition"
              >
                {recipe.is_favorited ? (
                  <HeartSolidIcon className="w-8 h-8 text-red-500" />
                ) : (
                  <HeartIcon className="w-8 h-8 text-gray-400" />
                )}
              </button>
            </div>

            <div className="flex flex-wrap gap-4 text-sm text-gray-600">
              <div className="flex items-center gap-2">
                <UserIcon className="w-5 h-5" />
                <Link to={`/users/${recipe.author_username}`} className="hover:text-primary-600">
                  {recipe.author_username}
                </Link>
              </div>
              <div className="flex items-center gap-2">
                <ClockIcon className="w-5 h-5" />
                <span>Prep: {formatTime(recipe.prep_time)}</span>
              </div>
              <div className="flex items-center gap-2">
                <ClockIcon className="w-5 h-5" />
                <span>Cook: {formatTime(recipe.cook_time)}</span>
              </div>
              <div className="flex items-center gap-2">
                <StarIcon className="w-5 h-5" />
                <span>{recipe.average_rating?.toFixed(1) || 'N/A'} ({recipe.ratings?.length || 0} reviews)</span>
              </div>
            </div>

            {recipe.tags && recipe.tags.length > 0 && (
              <div className="flex flex-wrap gap-2 mt-4">
                {recipe.tags.map((tag) => (
                  <span key={tag.id} className="badge badge-info">
                    {tag.name}
                  </span>
                ))}
              </div>
            )}
          </motion.div>

          {/* Ingredients */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.1 }}
            className="bg-white rounded-lg shadow-md p-6 mb-6"
          >
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-2xl font-bold">Ingredients</h2>
              <div className="flex items-center gap-2">
                <label className="text-sm text-gray-600">Servings:</label>
                <select
                  value={servings}
                  onChange={(e) => setServings(parseInt(e.target.value))}
                  className="input py-1 px-2 w-20"
                >
                  {[1, 2, 4, 6, 8, 12].map((num) => (
                    <option key={num} value={num}>
                      {num}
                    </option>
                  ))}
                </select>
              </div>
            </div>
            <ul className="space-y-2">
              {recipe.ingredients?.map((ingredient) => (
                <li key={ingredient.id} className="flex items-start gap-2">
                  <span className="text-primary-500 mt-1">•</span>
                  <span>
                    <strong>{scaleIngredient(ingredient.amount, recipe.servings, servings)}</strong>{' '}
                    {ingredient.unit} {ingredient.name}
                  </span>
                </li>
              ))}
            </ul>
          </motion.div>

          {/* Instructions */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.2 }}
            className="bg-white rounded-lg shadow-md p-6 mb-6"
          >
            <h2 className="text-2xl font-bold mb-4">Instructions</h2>
            <ol className="space-y-4">
              {recipe.steps?.map((step) => (
                <li key={step.id} className="flex gap-4">
                  <span className="flex-shrink-0 w-8 h-8 bg-primary-500 text-white rounded-full flex items-center justify-center font-semibold">
                    {step.order}
                  </span>
                  <div className="flex-1">
                    <p className="text-gray-700">{step.instruction}</p>
                    {step.image && (
                      <img
                        src={getMediaUrl(step.image)}
                        alt={`Step ${step.order}`}
                        className="mt-3 rounded-lg max-w-md"
                      />
                    )}
                  </div>
                </li>
              ))}
            </ol>
          </motion.div>

          {/* Reviews */}
          {recipe.ratings && recipe.ratings.length > 0 && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
              className="bg-white rounded-lg shadow-md p-6"
            >
              <h2 className="text-2xl font-bold mb-4">Reviews</h2>
              <div className="space-y-4">
                {recipe.ratings.map((rating) => (
                  <div key={rating.id} className="border-b last:border-0 pb-4 last:pb-0">
                    <div className="flex items-center justify-between mb-2">
                      <span className="font-medium">{rating.username}</span>
                      <div className="flex items-center gap-1">
                        {[...Array(5)].map((_, i) => (
                          <StarIcon
                            key={i}
                            className={`w-5 h-5 ${
                              i < rating.rating ? 'text-yellow-400 fill-yellow-400' : 'text-gray-300'
                            }`}
                          />
                        ))}
                      </div>
                    </div>
                    {rating.review && <p className="text-gray-600">{rating.review}</p>}
                    <p className="text-sm text-gray-400 mt-1">{formatRelativeTime(rating.created_at)}</p>
                  </div>
                ))}
              </div>
            </motion.div>
          )}
        </div>
      </div>
    </div>
  )
}

export default RecipeDetailPage