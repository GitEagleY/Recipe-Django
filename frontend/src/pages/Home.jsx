import { Link } from 'react-router-dom'
import { useEffect, useState } from 'react'
import { motion } from 'framer-motion'
import recipeService from '../services/recipes'
import LoadingSpinner from '../components/common/LoadingSpinner'
import { ArrowRightIcon } from '@heroicons/react/24/outline'

const Home = () => {
  const [popularRecipes, setPopularRecipes] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadPopularRecipes()
  }, [])

  const loadPopularRecipes = async () => {
    try {
      const data = await recipeService.getPopular()
      setPopularRecipes(data.slice(0, 6))
    } catch (error) {
      console.error('Error loading popular recipes:', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="bg-gradient-to-br from-primary-50 via-orange-50 to-yellow-50 py-20">
        <div className="container-custom">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
            className="text-center max-w-3xl mx-auto"
          >
            <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
              Discover & Share <span className="text-primary-600">Amazing Recipes</span>
            </h1>
            <p className="text-xl text-gray-600 mb-8">
              Join our community of food lovers. Explore thousands of recipes or share your culinary creations.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <Link to="/recipes" className="btn btn-primary btn-lg">
                Browse Recipes
              </Link>
              <Link to="/register" className="btn btn-outline btn-lg">
                Get Started Free
              </Link>
            </div>
          </motion.div>
        </div>
      </section>

      {/* Popular Recipes */}
      <section className="py-16">
        <div className="container-custom">
          <div className="flex items-center justify-between mb-8">
            <h2 className="text-3xl font-bold text-gray-900">Popular Recipes</h2>
            <Link to="/recipes" className="text-primary-600 hover:text-primary-700 flex items-center gap-2">
              View All <ArrowRightIcon className="w-5 h-5" />
            </Link>
          </div>

          {loading ? (
            <LoadingSpinner className="py-20" />
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {popularRecipes.map((recipe) => (
                <Link
                  key={recipe.id}
                  to={`/recipes/${recipe.slug}`}
                  className="card card-hover"
                >
                  {recipe.featured_image && (
                    <img
                      src={recipe.featured_image}
                      alt={recipe.title}
                      className="w-full h-48 object-cover"
                    />
                  )}
                  <div className="p-4">
                    <h3 className="text-xl font-semibold mb-2">{recipe.title}</h3>
                    <p className="text-gray-600 line-clamp-2 mb-4">{recipe.description}</p>
                    <div className="flex items-center justify-between text-sm text-gray-500">
                      <span>⏱️ {recipe.total_time} min</span>
                      <span>👨‍🍳 {recipe.servings} servings</span>
                      <span>👁️ {recipe.views_count} views</span>
                    </div>
                  </div>
                </Link>
              ))}
            </div>
          )}
        </div>
      </section>

      {/* Features */}
      <section className="bg-gray-50 py-16">
        <div className="container-custom">
          <h2 className="text-3xl font-bold text-center text-gray-900 mb-12">
            Why Recipe Showcase?
          </h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div className="text-center">
              <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-3xl">📝</span>
              </div>
              <h3 className="text-xl font-semibold mb-2">Easy to Use</h3>
              <p className="text-gray-600">
                Create and share recipes with our intuitive interface
              </p>
            </div>
            <div className="text-center">
              <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-3xl">🔍</span>
              </div>
              <h3 className="text-xl font-semibold mb-2">Discover More</h3>
              <p className="text-gray-600">
                Find recipes by category, difficulty, cooking time, and more
              </p>
            </div>
            <div className="text-center">
              <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4">
                <span className="text-3xl">❤️</span>
              </div>
              <h3 className="text-xl font-semibold mb-2">Save Favorites</h3>
              <p className="text-gray-600">
                Build your personal collection of favorite recipes
              </p>
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Home