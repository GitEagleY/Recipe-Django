const AboutPage = () => {
  return (
    <div className="min-h-screen bg-gray-50 py-12">
      <div className="container-custom max-w-4xl">
        <h1 className="text-5xl font-bold text-center mb-8">About Recipe Showcase</h1>
        
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-3xl font-semibold mb-4">Our Mission</h2>
          <p className="text-gray-700 text-lg mb-4">
            Recipe Showcase is dedicated to bringing food lovers together through the universal language of cooking.
            We believe that every recipe tells a story, and we're here to help you share yours.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">👩‍🍳</div>
            <h3 className="text-xl font-semibold mb-2">Share Your Recipes</h3>
            <p className="text-gray-600">Create and share your favorite recipes with the world</p>
          </div>
          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">🔍</div>
            <h3 className="text-xl font-semibold mb-2">Discover New Dishes</h3>
            <p className="text-gray-600">Explore thousands of recipes from around the globe</p>
          </div>
          <div className="bg-white rounded-lg shadow-md p-6 text-center">
            <div className="text-4xl mb-4">❤️</div>
            <h3 className="text-xl font-semibold mb-2">Build Your Collection</h3>
            <p className="text-gray-600">Save and organize your favorite recipes</p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default AboutPage