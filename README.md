# Recipe Showcase Platform

A modern recipe sharing platform built with Django, React, Celery, Redis, and PostgreSQL.

## Features

- 📝 Recipe CRUD with ingredients and step-by-step instructions
- 🖼️ Image upload and processing
- 🏷️ Categories and tags
- 🔍 Full-text search
- ⭐ Ratings and reviews
- 🔖 Favorites and bookmarks
- 👤 User authentication and profiles
- 📱 Mobile-responsive design
- 🎨 Smooth animations with Tailwind CSS
- 🔧 Async task processing with Celery
- ⚡ Redis caching for performance
- 🎯 SEO optimized with schema.org markup

## Tech Stack

### Backend
- Django 5.0
- Django REST Framework
- PostgreSQL 16
- Redis 7
- Celery 5
- Pillow (image processing)

### Frontend
- React 18
- React Router
- Tailwind CSS
- Axios
- Framer Motion (animations)

### DevOps
- Docker & Docker Compose
- Nginx
- Gunicorn

## Project Structure

```
recipe-showcase/
├── backend/
│   ├── apps/
│   │   ├── recipes/
│   │   ├── users/
│   │   └── core/
│   ├── config/
│   ├── requirements/
│   └── manage.py
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   └── utils/
│   └── package.json
├── docker/
│   ├── backend/
│   ├── frontend/
│   └── nginx/
├── envs/
│   ├── .env.local
│   ├── .env.dev
│   ├── .env.stage
│   └── .env.prod
└── docker-compose.*.yml
```

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Git

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd recipe-showcase
```

### 2. Set up environment variables
```bash
cp envs/.env.local.example envs/.env.local
# Edit envs/.env.local with your settings
```

### 3. Build and run (Local Development)
```bash
docker-compose -f docker-compose.local.yml up --build
```

### 4. Access the application
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api/
- Admin Panel: http://localhost:8000/admin/

### 5. Create superuser
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py createsuperuser
```

## Development

### Running tests
```bash
# Backend tests
docker-compose -f docker-compose.local.yml exec backend python manage.py test

# Frontend tests
docker-compose -f docker-compose.local.yml exec frontend npm test
```

### Database migrations
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py makemigrations
docker-compose -f docker-compose.local.yml exec backend python manage.py migrate
```

### Accessing containers
```bash
# Backend shell
docker-compose -f docker-compose.local.yml exec backend python manage.py shell

# Database
docker-compose -f docker-compose.local.yml exec db psql -U postgres -d recipe_db

# Redis CLI
docker-compose -f docker-compose.local.yml exec redis redis-cli
```

## Environment-specific Deployment

### Development
```bash
docker-compose -f docker-compose.dev.yml up -d
```

### Staging
```bash
docker-compose -f docker-compose.stage.yml up -d
```

### Production
```bash
docker-compose -f docker-compose.prod.yml up -d
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/api/docs/
- ReDoc: http://localhost:8000/api/redoc/

## Contributing

1. Create a feature branch
2. Make your changes
3. Write/update tests
4. Submit a pull request

## License

MIT License
