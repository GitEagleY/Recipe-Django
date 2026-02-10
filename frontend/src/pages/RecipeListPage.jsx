import { useState, useEffect } from 'react'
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

export default RecipeListPage