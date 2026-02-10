#!/usr/bin/env python3
import os

pages_content = {
    'RecipeListPage.jsx': '''import { useState, useEffect } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Link } from 'react-router-dom'
import recipeService from '../services/recipes'
import categoryService from '../services/categories'
import LoadingSpinner from '../components/common/LoadingSpinner'
import ErrorMessage from '../components/common/ErrorMessage'
import { DIFFICULTY_LEVELS, formatTime, getMediaUrl } from '../utils/helpers'

const RecipeListPage = () => {
  const [searchParams, setSearchParams] = useSearchParams()
  const [recipes, setRecipes] = useState([])
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [pagination, setPagination] = useState({ count: 0, next: null, previous: null })

  const searchQuery = searchParams.get('search') || ''
  const categoryFilter = searchParams.get('category') || ''
  const difficultyFilter = searchParams.get('difficulty') || ''
  const sortBy = searchParams.get('ordering') || '-created_at'

  useEffect(() => {
    loadCategories()
  }, [])

  useEffect(() => {
    loadRecipes()
  }, [searchQuery, categoryFilter, difficultyFilter, sortBy])

  const loadCategories = async () => {
    try {
      const data = await categoryService.getAll()
      setCategories(data)
    } catch (err) {
      console.error('Error loading categories:', err)
    }
  }

  const loadRecipes = async () => {
    try {
      setLoading(true)
      setError(null)
      const params = {}
      if (searchQuery) params.search = searchQuery
      if (categoryFilter) params.category = categoryFilter
      if (difficultyFilter) params.difficulty = difficultyFilter
      if (sortBy) params.ordering = sortBy

      const data = await recipeService.getAll(params)
      setRecipes(data.results || data)
      setPagination({
        count: data.count,
        next: data.next,
        previous: data.previous,
      })
    } catch (err) {
      setError('Failed to load recipes. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const handleFilterChange = (key, value) => {
    const params = new URLSearchParams(searchParams)
    if (value) {
      params.set(key, value)
    } else {
      params.delete(key)
    }
    setSearchParams(params)
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container-custom">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-4xl font-bold text-gray-900 mb-2">All Recipes</h1>
          {searchQuery && (
            <p className="text-gray-600">Search results for "{searchQuery}"</p>
          )}
        </div>

        {/* Filters */}
        <div className="bg-white rounded-lg shadow-md p-4 mb-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="label">Category</label>
              <select
                value={categoryFilter}
                onChange={(e) => handleFilterChange('category', e.target.value)}
                className="input"
              >
                <option value="">All Categories</option>
                {categories.map((cat) => (
                  <option key={cat.id} value={cat.slug}>
                    {cat.name}
                  </option>
                ))}
              </select>
            </div>
            <div>
              <label className="label">Difficulty</label>
              <select
                value={difficultyFilter}
                onChange={(e) => handleFilterChange('difficulty', e.target.value)}
                className="input"
              >
                <option value="">All Levels</option>
                <option value="easy">Easy</option>
                <option value="medium">Medium</option>
                <option value="hard">Hard</option>
              </select>
            </div>
            <div>
              <label className="label">Sort By</label>
              <select
                value={sortBy}
                onChange={(e) => handleFilterChange('ordering', e.target.value)}
                className="input"
              >
                <option value="-created_at">Newest First</option>
                <option value="created_at">Oldest First</option>
                <option value="-views_count">Most Popular</option>
                <option value="prep_time">Quickest Prep</option>
                <option value="title">A-Z</option>
              </select>
            </div>
          </div>
        </div>

        {/* Content */}
        {loading ? (
          <LoadingSpinner className="py-20" />
        ) : error ? (
          <ErrorMessage message={error} onRetry={loadRecipes} />
        ) : recipes.length === 0 ? (
          <div className="text-center py-20">
            <p className="text-gray-600 text-lg">No recipes found.</p>
          </div>
        ) : (
          <>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
              {recipes.map((recipe) => (
                <Link
                  key={recipe.id}
                  to={`/recipes/${recipe.slug}`}
                  className="card card-hover"
                >
                  {recipe.featured_image && (
                    <img
                      src={getMediaUrl(recipe.featured_image)}
                      alt={recipe.title}
                      className="w-full h-48 object-cover"
                    />
                  )}
                  <div className="p-4">
                    <div className="flex items-center gap-2 mb-2">
                      {recipe.category && (
                        <span className="badge badge-info text-xs">
                          {recipe.category.name}
                        </span>
                      )}
                      <span className={`badge text-xs ${DIFFICULTY_LEVELS[recipe.difficulty]?.color || 'badge-info'}`}>
                        {recipe.difficulty}
                      </span>
                    </div>
                    <h3 className="text-xl font-semibold mb-2">{recipe.title}</h3>
                    <p className="text-gray-600 line-clamp-2 mb-4">{recipe.description}</p>
                    <div className="flex items-center justify-between text-sm text-gray-500">
                      <span>⏱️ {formatTime(recipe.total_time)}</span>
                      <span>👨‍🍳 {recipe.servings}</span>
                      <span>⭐ {recipe.average_rating?.toFixed(1) || 'N/A'}</span>
                    </div>
                  </div>
                </Link>
              ))}
            </div>

            {/* Pagination */}
            {(pagination.next || pagination.previous) && (
              <div className="flex justify-center gap-4">
                {pagination.previous && (
                  <button className="btn btn-outline">Previous</button>
                )}
                {pagination.next && (
                  <button className="btn btn-outline">Next</button>
                )}
              </div>
            )}
          </>
        )}
      </div>
    </div>
  )
}

export default RecipeListPage''',

    'RecipeDetailPage.jsx': '''import { useState, useEffect } from 'react'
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

export default RecipeDetailPage''',

    'LoginPage.jsx': '''import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useForm } from 'react-hook-form'
import { yupResolver } from '@hookform/resolvers/yup'
import { loginSchema } from '../utils/validators'
import { useAuth } from '../context/AuthContext'

const LoginPage = () => {
  const { login } = useAuth()
  const navigate = useNavigate()
  const [isLoading, setIsLoading] = useState(false)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm({
    resolver: yupResolver(loginSchema),
  })

  const onSubmit = async (data) => {
    setIsLoading(true)
    const result = await login(data)
    setIsLoading(false)
    
    if (result.success) {
      navigate('/')
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full">
        <div className="bg-white rounded-lg shadow-md p-8">
          <div className="text-center mb-8">
            <h2 className="text-3xl font-bold text-gray-900">Welcome Back</h2>
            <p className="mt-2 text-gray-600">Sign in to your account</p>
          </div>

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
            <div>
              <label className="label">Email Address</label>
              <input
                {...register('email')}
                type="email"
                className={`input ${errors.email ? 'input-error' : ''}`}
                placeholder="you@example.com"
              />
              {errors.email && (
                <p className="error-message">{errors.email.message}</p>
              )}
            </div>

            <div>
              <label className="label">Password</label>
              <input
                {...register('password')}
                type="password"
                className={`input ${errors.password ? 'input-error' : ''}`}
                placeholder="••••••••"
              />
              {errors.password && (
                <p className="error-message">{errors.password.message}</p>
              )}
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="w-full btn btn-primary"
            >
              {isLoading ? 'Signing in...' : 'Sign In'}
            </button>
          </form>

          <div className="mt-6 text-center">
            <p className="text-gray-600">
              Don't have an account?{' '}
              <Link to="/register" className="text-primary-600 hover:text-primary-700 font-medium">
                Sign up
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default LoginPage''',

    'RegisterPage.jsx': '''import { useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useForm } from 'react-hook-form'
import { yupResolver } from '@hookform/resolvers/yup'
import { registerSchema } from '../utils/validators'
import { useAuth } from '../context/AuthContext'

const RegisterPage = () => {
  const { register: registerUser } = useAuth()
  const navigate = useNavigate()
  const [isLoading, setIsLoading] = useState(false)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm({
    resolver: yupResolver(registerSchema),
  })

  const onSubmit = async (data) => {
    setIsLoading(true)
    const result = await registerUser(data)
    setIsLoading(false)
    
    if (result.success) {
      navigate('/')
    }
  }

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-md w-full">
        <div className="bg-white rounded-lg shadow-md p-8">
          <div className="text-center mb-8">
            <h2 className="text-3xl font-bold text-gray-900">Create Account</h2>
            <p className="mt-2 text-gray-600">Join our recipe community</p>
          </div>

          <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
            <div>
              <label className="label">Username</label>
              <input
                {...register('username')}
                type="text"
                className={`input ${errors.username ? 'input-error' : ''}`}
                placeholder="johndoe"
              />
              {errors.username && (
                <p className="error-message">{errors.username.message}</p>
              )}
            </div>

            <div>
              <label className="label">Email Address</label>
              <input
                {...register('email')}
                type="email"
                className={`input ${errors.email ? 'input-error' : ''}`}
                placeholder="you@example.com"
              />
              {errors.email && (
                <p className="error-message">{errors.email.message}</p>
              )}
            </div>

            <div>
              <label className="label">Password</label>
              <input
                {...register('password')}
                type="password"
                className={`input ${errors.password ? 'input-error' : ''}`}
                placeholder="••••••••"
              />
              {errors.password && (
                <p className="error-message">{errors.password.message}</p>
              )}
            </div>

            <div>
              <label className="label">Confirm Password</label>
              <input
                {...register('confirmPassword')}
                type="password"
                className={`input ${errors.confirmPassword ? 'input-error' : ''}`}
                placeholder="••••••••"
              />
              {errors.confirmPassword && (
                <p className="error-message">{errors.confirmPassword.message}</p>
              )}
            </div>

            <button
              type="submit"
              disabled={isLoading}
              className="w-full btn btn-primary"
            >
              {isLoading ? 'Creating account...' : 'Sign Up'}
            </button>
          </form>

          <div className="mt-6 text-center">
            <p className="text-gray-600">
              Already have an account?{' '}
              <Link to="/login" className="text-primary-600 hover:text-primary-700 font-medium">
                Sign in
              </Link>
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default RegisterPage'''
}

# Write all page files
for filename, content in pages_content.items():
    filepath = os.path.join('frontend/src/pages', filename)
    with open(filepath, 'w') as f:
        f.write(content)
    print(f"Created {filepath}")

print("\nAll page files created successfully!")
