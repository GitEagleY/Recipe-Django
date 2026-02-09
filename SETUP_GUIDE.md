# Recipe Showcase - Complete Setup Guide

This guide will walk you through setting up the Recipe Showcase project from scratch to a running application.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Project Initialization](#project-initialization)
3. [Backend Setup](#backend-setup)
4. [Frontend Setup](#frontend-setup)
5. [Docker Configuration](#docker-configuration)
6. [Running the Application](#running-the-application)
7. [Testing](#testing)
8. [Deployment](#deployment)

---

## Prerequisites

### Required Software
- **Git** (2.30+)
- **Docker** (20.10+)
- **Docker Compose** (2.0+)
- **Node.js** (18.x) - for local frontend development
- **Python** (3.11+) - for local backend development (optional)

### Knowledge Requirements
- Basic understanding of Django, React, Docker
- Familiarity with REST APIs
- Basic command line skills

---

## Step 1: Project Initialization

### 1.1 Create Repository

```bash
# Initialize git repository
git init recipe-showcase
cd recipe-showcase

# Create initial commit
git add .
git commit -m "Initial project structure"

# Add remote (replace with your repository URL)
git remote add origin <your-repo-url>
git push -u origin main
```

### 1.2 Project Structure Verification

Ensure you have the following directory structure:

```
recipe-showcase/
├── backend/
│   ├── apps/
│   ├── config/
│   ├── requirements/
│   └── manage.py (to be created)
├── frontend/
│   ├── public/
│   ├── src/
│   └── package.json (to be created)
├── docker/
│   ├── backend/
│   ├── frontend/
│   └── nginx/
├── envs/
│   └── .env.local.example
├── docker-compose.local.yml
├── docker-compose.prod.yml
├── .gitignore
└── README.md
```

---

## Step 2: Backend Setup

### 2.1 Create Django manage.py

```bash
cd backend
```

Create `manage.py`:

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

Make it executable:
```bash
chmod +x manage.py
```

### 2.2 Create App __init__ Files

```bash
# Create __init__.py files for all apps
touch apps/__init__.py
touch apps/core/__init__.py
touch apps/users/__init__.py
touch apps/recipes/__init__.py

# Create admin.py files
touch apps/core/admin.py
touch apps/users/admin.py
touch apps/recipes/admin.py

# Create apps.py files
```

For `apps/users/apps.py`:
```python
from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.users'
```

For `apps/recipes/apps.py`:
```python
from django.apps import AppConfig


class RecipesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.recipes'
    
    def ready(self):
        import apps.recipes.signals
```

For `apps/core/apps.py`:
```python
from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.core'
```

### 2.3 Create Admin Interfaces

File: `apps/users/admin.py`:
```python
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ['email', 'username', 'first_name', 'last_name', 'is_staff']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('bio', 'avatar', 'website', 'location')}),
    )
```

File: `apps/recipes/admin.py`:
```python
from django.contrib import admin
from .models import Category, Tag, Recipe, Ingredient, Step, Rating, Favorite


class IngredientInline(admin.TabularInline):
    model = Ingredient
    extra = 3


class StepInline(admin.StackedInline):
    model = Step
    extra = 3


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'created_at']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'difficulty', 'is_published', 'created_at']
    list_filter = ['category', 'difficulty', 'is_published', 'created_at']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [IngredientInline, StepInline]


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['recipe', 'user', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ['user', 'recipe', 'created_at']
    list_filter = ['created_at']
```

---

## Step 3: Frontend Setup

### 3.1 Initialize React App

```bash
cd ../frontend

# Create package.json
npm init -y

# Install dependencies
npm install react react-dom react-router-dom
npm install axios
npm install @headlessui/react @heroicons/react
npm install framer-motion
npm install react-hook-form yup @hookform/resolvers
npm install react-hot-toast
npm install date-fns

# Install TailwindCSS
npm install -D tailwindcss postcss autoprefixer
npx tailwindcss init -p

# Install dev dependencies
npm install -D @vitejs/plugin-react vite
```

### 3.2 Create Tailwind Configuration

File: `tailwind.config.js`:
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

### 3.3 Update package.json Scripts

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
  }
}
```

### 3.4 Create Vite Configuration

File: `vite.config.js`:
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

---

## Step 4: Environment Configuration

### 4.1 Copy Environment File

```bash
cd ..
cp envs/.env.local.example envs/.env.local
```

### 4.2 Generate Django Secret Key

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the output and update `SECRET_KEY` in `envs/.env.local`

### 4.3 Update Environment Variables

Edit `envs/.env.local` with your settings:
```env
DEBUG=True
SECRET_KEY=<your-generated-secret-key>
DJANGO_SETTINGS_MODULE=config.settings.local
ALLOWED_HOSTS=localhost,127.0.0.1

POSTGRES_DB=recipe_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres123
POSTGRES_HOST=db
POSTGRES_PORT=5432
DATABASE_URL=postgresql://postgres:postgres123@db:5432/recipe_db

REDIS_URL=redis://redis:6379/0
CELERY_BROKER_URL=redis://redis:6379/0
CELERY_RESULT_BACKEND=redis://redis:6379/0

# ... rest of the settings
```

---

## Step 5: Build and Run with Docker

### 5.1 Build Docker Images

```bash
# Build all services
docker-compose -f docker-compose.local.yml build
```

### 5.2 Start Services

```bash
# Start all services in detached mode
docker-compose -f docker-compose.local.yml up -d

# View logs
docker-compose -f docker-compose.local.yml logs -f
```

### 5.3 Run Database Migrations

```bash
# Run migrations
docker-compose -f docker-compose.local.yml exec backend python manage.py migrate

# Create superuser
docker-compose -f docker-compose.local.yml exec backend python manage.py createsuperuser
```

### 5.4 Load Initial Data (Optional)

Create `backend/fixtures/initial_data.json`:
```json
[
  {
    "model": "recipes.category",
    "pk": 1,
    "fields": {
      "name": "Breakfast",
      "slug": "breakfast",
      "description": "Start your day right",
      "icon": "☀️"
    }
  },
  {
    "model": "recipes.category",
    "pk": 2,
    "fields": {
      "name": "Lunch",
      "slug": "lunch",
      "description": "Midday meals",
      "icon": "🍱"
    }
  }
]
```

Load it:
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py loaddata initial_data
```

---

## Step 6: Access the Application

### URLs:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/
- **API Docs**: http://localhost:8000/api/docs/

### Test API:
```bash
# Get categories
curl http://localhost:8000/api/recipes/categories/

# Register user
curl -X POST http://localhost:8000/api/auth/users/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123"
  }'
```

---

## Step 7: Development Workflow

### 7.1 Make Model Changes

```bash
# After changing models
docker-compose -f docker-compose.local.yml exec backend python manage.py makemigrations
docker-compose -f docker-compose.local.yml exec backend python manage.py migrate
```

### 7.2 Django Shell

```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py shell
```

### 7.3 View Logs

```bash
# All services
docker-compose -f docker-compose.local.yml logs -f

# Specific service
docker-compose -f docker-compose.local.yml logs -f backend
docker-compose -f docker-compose.local.yml logs -f celery_worker
```

### 7.4 Restart Services

```bash
# Restart specific service
docker-compose -f docker-compose.local.yml restart backend

# Restart all
docker-compose -f docker-compose.local.yml restart
```

---

## Step 8: Testing

### 8.1 Backend Tests

Create `backend/apps/recipes/tests.py`:
```python
from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import Recipe, Category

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
```

Run tests:
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py test
```

---

## Step 9: Production Deployment

### 9.1 Create Production Environment

```bash
cp envs/.env.local.example envs/.env.prod
```

Update with production values:
- Strong SECRET_KEY
- DEBUG=False
- Production database credentials
- Email configuration
- ALLOWED_HOSTS with your domain

### 9.2 Build Production Images

```bash
docker-compose -f docker-compose.prod.yml build
```

### 9.3 Deploy

```bash
docker-compose -f docker-compose.prod.yml up -d
```

### 9.4 Collect Static Files

```bash
docker-compose -f docker-compose.prod.yml exec backend python manage.py collectstatic --noinput
```

---

## Troubleshooting

### Common Issues:

**1. Port already in use:**
```bash
# Find process using port
lsof -i :8000
# Kill it
kill -9 <PID>
```

**2. Database connection errors:**
```bash
# Check if database is ready
docker-compose -f docker-compose.local.yml exec db pg_isready -U postgres
```

**3. Redis connection errors:**
```bash
# Check Redis
docker-compose -f docker-compose.local.yml exec redis redis-cli ping
```

**4. Clear everything and start fresh:**
```bash
docker-compose -f docker-compose.local.yml down -v
docker-compose -f docker-compose.local.yml up --build
```

---

## Next Steps

1. **Implement remaining views and API endpoints**
2. **Build React components**
3. **Add comprehensive testing**
4. **Set up CI/CD pipeline**
5. **Configure monitoring and logging**
6. **Implement advanced features** (search, recommendations, etc.)

---

## Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [React Documentation](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Celery Documentation](https://docs.celeryproject.org/)
