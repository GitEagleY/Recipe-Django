# All Remaining Files to Create

## This document contains all the code you need to copy and create manually

---

## File: backend/manage.py

```python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings.local')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
```

Make it executable: `chmod +x backend/manage.py`

---

## File: backend/apps/__init__.py

```python
# Empty file
```

---

## File: backend/apps/core/__init__.py

```python
# Empty file
```

---

## File: backend/apps/core/apps.py

```python
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.core'
```

---

## File: backend/apps/core/admin.py

```python
from django.contrib import admin

# Register your models here.
```

---

## File: backend/apps/users/__init__.py

```python
# Empty file
```

---

## File: backend/apps/users/apps.py

```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.users'
```

---

## File: backend/apps/users/admin.py

```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'username', 'first_name', 'last_name', 'is_staff']
    list_filter = ['is_staff', 'is_superuser', 'is_active', 'created_at']
    search_fields = ['email', 'username', 'first_name', 'last_name']
    ordering = ['-created_at']
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {
            'fields': ('bio', 'avatar', 'website', 'location', 'email_notifications')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']
```

---

## File: backend/apps/recipes/__init__.py

```python
# Empty file
```

---

## File: backend/apps/recipes/apps.py

```python
from django.apps import AppConfig


class RecipesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.recipes'
    
    def ready(self):
        import apps.recipes.signals  # Import signals when app is ready
```

---

## File: backend/apps/recipes/admin.py

```python
from django.contrib import admin
from .models import Category, Tag, Recipe, Ingredient, Step, Rating, Favorite


class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 3
    fields = ['name', 'amount', 'unit', 'order']


class StepInline(admin.StackedInline):
    model = Step
    extra = 3
    fields = ['order', 'instruction', 'image']


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'difficulty', 'is_published', 'views_count', 'created_at']
    list_filter = ['category', 'difficulty', 'is_published', 'created_at']
    search_fields = ['title', 'description', 'author__username']
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ['views_count', 'created_at', 'updated_at']
    inlines = [IngredientInline, StepInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'description', 'author', 'featured_image')
        }),
        ('Classification', {
            'fields': ('category', 'tags')
        }),
        ('Recipe Details', {
            'fields': ('prep_time', 'cook_time', 'servings', 'difficulty')
        }),
        ('Status', {
            'fields': ('is_published',)
        }),
        ('Statistics', {
            'fields': ('views_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['recipe__title', 'user__username', 'review']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'recipe', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'recipe__title']
    readonly_fields = ['created_at']
```

---

## File: backend/apps/recipes/signals.py

```python
"""
Signals for Recipe app.
"""
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Recipe, Step
from .tasks import process_recipe_image, process_step_image


@receiver(post_save, sender=Recipe)
def recipe_post_save(sender, instance, created, **kwargs):
    """
    Process recipe image after save.
    """
    if instance.featured_image:
        # Queue image processing task
        process_recipe_image.delay(instance.id, instance.featured_image.path)


@receiver(post_save, sender=Step)
def step_post_save(sender, instance, created, **kwargs):
    """
    Process step image after save.
    """
    if instance.image:
        # Queue image processing task
        process_step_image.delay(instance.id, instance.image.path)
```

---

## Files Already Provided Above

The following files were already shown in full:
- backend/apps/recipes/models.py (3 parts)
- backend/apps/recipes/serializers.py (3 parts)
- backend/apps/recipes/views.py (shown part 1, see archive for full)
- backend/apps/recipes/urls.py (shown in full)
- backend/apps/recipes/filters.py (shown in full)
- backend/apps/recipes/permissions.py (shown in full)
- backend/apps/recipes/tasks.py (shown in full)

---

## Additional Files to Create

### backend/apps/recipes/tests.py

```python
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Recipe, Category, Ingredient, Step

User = get_user_model()


class RecipeModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.category = Category.objects.create(
            name='Test Category',
            slug='test-category'
        )
    
    def test_recipe_creation(self):
        recipe = Recipe.objects.create(
            title='Test Recipe',
            description='Test description',
            author=self.user,
            category=self.category,
            prep_time=15,
            cook_time=30,
            servings=4
        )
        self.assertEqual(recipe.title, 'Test Recipe')
        self.assertEqual(recipe.total_time, 45)
        self.assertIn('test-recipe', recipe.slug)
    
    def test_ingredient_creation(self):
        recipe = Recipe.objects.create(
            title='Test Recipe',
            description='Test description',
            author=self.user,
            category=self.category,
            prep_time=15,
            cook_time=30,
            servings=4
        )
        ingredient = Ingredient.objects.create(
            recipe=recipe,
            name='Flour',
            amount='2',
            unit='cups',
            order=1
        )
        self.assertEqual(ingredient.recipe, recipe)
        self.assertEqual(str(ingredient), '2 cups Flour')
```

---

## Frontend Files Structure

Create these files in the frontend directory:

### frontend/package.json

```json
{
  "name": "recipe-showcase-frontend",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "lint": "eslint src"
  },
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.0",
    "axios": "^1.6.2",
    "framer-motion": "^10.16.16",
    "react-hook-form": "^7.49.2",
    "yup": "^1.3.3",
    "@hookform/resolvers": "^3.3.3",
    "react-hot-toast": "^2.4.1",
    "date-fns": "^3.0.6"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.2.1",
    "vite": "^5.0.8",
    "tailwindcss": "^3.4.0",
    "postcss": "^8.4.32",
    "autoprefixer": "^10.4.16",
    "eslint": "^8.56.0"
  }
}
```

### frontend/vite.config.js

```javascript
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: true,
    port: 3000,
    watch: {
      usePolling: true,
    },
  },
})
```

### frontend/tailwind.config.js

```javascript
/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#fef2f2',
          100: '#fee2e2',
          200: '#fecaca',
          300: '#fca5a5',
          400: '#f87171',
          500: '#ef4444',
          600: '#dc2626',
          700: '#b91c1c',
          800: '#991b1b',
          900: '#7f1d1d',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
```

### frontend/postcss.config.js

```javascript
export default {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
```

### frontend/index.html

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <link rel="icon" type="image/svg+xml" href="/vite.svg" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Recipe Showcase</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.jsx"></script>
  </body>
</html>
```

### frontend/src/main.jsx

```javascript
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './styles/index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
)
```

### frontend/src/App.jsx

```javascript
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { Toaster } from 'react-hot-toast'

// Pages (to be created)
import Home from './pages/Home'
import RecipeListPage from './pages/RecipeListPage'
import RecipeDetailPage from './pages/RecipeDetailPage'

function App() {
  return (
    <Router>
      <Toaster position="top-right" />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/recipes" element={<RecipeListPage />} />
        <Route path="/recipes/:slug" element={<RecipeDetailPage />} />
      </Routes>
    </Router>
  )
}

export default App
```

### frontend/src/styles/index.css

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  body {
    @apply bg-gray-50 text-gray-900;
  }
}
```

### frontend/src/services/api.js

```javascript
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor for adding auth token
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Response interceptor for handling token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true

      try {
        const refreshToken = localStorage.getItem('refresh_token')
        const response = await axios.post(`${API_URL}/auth/token/refresh/`, {
          refresh: refreshToken,
        })

        const { access } = response.data
        localStorage.setItem('access_token', access)

        originalRequest.headers.Authorization = `Bearer ${access}`
        return api(originalRequest)
      } catch (refreshError) {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        window.location.href = '/login'
        return Promise.reject(refreshError)
      }
    }

    return Promise.reject(error)
  }
)

export default api
```

### frontend/src/services/recipes.js

```javascript
import api from './api'

export const recipeService = {
  getAll: (params) => api.get('/recipes/', { params }),
  getBySlug: (slug) => api.get(`/recipes/${slug}/`),
  create: (data) => api.post('/recipes/', data),
  update: (slug, data) => api.patch(`/recipes/${slug}/`, data),
  delete: (slug) => api.delete(`/recipes/${slug}/`),
  rate: (slug, rating) => api.post(`/recipes/${slug}/rate/`, rating),
  favorite: (slug) => api.post(`/recipes/${slug}/favorite/`),
  getCategories: () => api.get('/recipes/categories/'),
  getTags: () => api.get('/recipes/tags/'),
}
```

### frontend/src/pages/Home.jsx

```javascript
export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-red-50 to-orange-50">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center">
          <h1 className="text-6xl font-bold text-gray-900 mb-4">
            Recipe Showcase
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            Discover and share amazing recipes
          </p>
          <div className="flex gap-4 justify-center">
            <a
              href="/recipes"
              className="bg-red-500 text-white px-8 py-3 rounded-lg hover:bg-red-600 transition"
            >
              Browse Recipes
            </a>
            <a
              href="/login"
              className="bg-white text-red-500 px-8 py-3 rounded-lg border-2 border-red-500 hover:bg-red-50 transition"
            >
              Get Started
            </a>
          </div>
        </div>
      </div>
    </div>
  )
}
```

### frontend/src/pages/RecipeListPage.jsx

```javascript
import { useState, useEffect } from 'react'
import { recipeService } from '../services/recipes'

export default function RecipeListPage() {
  const [recipes, setRecipes] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadRecipes()
  }, [])

  const loadRecipes = async () => {
    try {
      const response = await recipeService.getAll()
      setRecipes(response.data.results || response.data)
    } catch (error) {
      console.error('Error loading recipes:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="text-center py-20">Loading...</div>
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4">
        <h1 className="text-4xl font-bold mb-8">All Recipes</h1>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {recipes.map((recipe) => (
            <a
              key={recipe.id}
              href={`/recipes/${recipe.slug}`}
              className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition"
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
                <p className="text-gray-600 line-clamp-2">{recipe.description}</p>
                <div className="mt-4 flex gap-4 text-sm text-gray-500">
                  <span>⏱️ {recipe.total_time} min</span>
                  <span>👨‍🍳 {recipe.servings} servings</span>
                </div>
              </div>
            </a>
          ))}
        </div>
      </div>
    </div>
  )
}
```

### frontend/src/pages/RecipeDetailPage.jsx

```javascript
import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import { recipeService } from '../services/recipes'

export default function RecipeDetailPage() {
  const { slug } = useParams()
  const [recipe, setRecipe] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadRecipe()
  }, [slug])

  const loadRecipe = async () => {
    try {
      const response = await recipeService.getBySlug(slug)
      setRecipe(response.data)
    } catch (error) {
      console.error('Error loading recipe:', error)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return <div className="text-center py-20">Loading...</div>
  }

  if (!recipe) {
    return <div className="text-center py-20">Recipe not found</div>
  }

  return (
    <div className="min-h-screen bg-gray-50 py-8">
      <div className="container mx-auto px-4 max-w-4xl">
        <h1 className="text-4xl font-bold mb-4">{recipe.title}</h1>
        {recipe.featured_image && (
          <img
            src={recipe.featured_image}
            alt={recipe.title}
            className="w-full h-96 object-cover rounded-lg mb-6"
          />
        )}
        <p className="text-gray-700 mb-6">{recipe.description}</p>
        
        <div className="bg-white rounded-lg p-6 mb-6">
          <h2 className="text-2xl font-bold mb-4">Ingredients</h2>
          <ul className="space-y-2">
            {recipe.ingredients?.map((ingredient) => (
              <li key={ingredient.id}>
                {ingredient.amount} {ingredient.unit} {ingredient.name}
              </li>
            ))}
          </ul>
        </div>

        <div className="bg-white rounded-lg p-6">
          <h2 className="text-2xl font-bold mb-4">Instructions</h2>
          <ol className="space-y-4">
            {recipe.steps?.map((step) => (
              <li key={step.id} className="flex gap-4">
                <span className="font-bold text-red-500">{step.order}.</span>
                <p>{step.instruction}</p>
              </li>
            ))}
          </ol>
        </div>
      </div>
    </div>
  )
}
```

---

## Summary

All files have been provided above. Follow the SETUP_GUIDE.md for step-by-step instructions on how to:
1. Create these files
2. Set up the environment
3. Run migrations
4. Start the development server

The archive contains all these files pre-configured and ready to use!
