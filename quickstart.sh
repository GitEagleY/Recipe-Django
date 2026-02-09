#!/bin/bash

# Recipe Showcase - Quick Start Script
# This script will help you get the application running quickly

set -e

echo "======================================"
echo "Recipe Showcase - Quick Start"
echo "======================================"
echo ""

# Check for Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

# Check for Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

echo "✓ Docker and Docker Compose are installed"
echo ""

# Check if .env.local exists
if [ ! -f "envs/.env.local" ]; then
    echo "📝 Creating environment file..."
    cp envs/.env.local.example envs/.env.local
    
    # Generate Django secret key
    SECRET_KEY=$(python3 -c "import secrets; print(secrets.token_urlsafe(50))" 2>/dev/null || openssl rand -base64 50)
    
    # Update secret key in .env.local (works on both macOS and Linux)
    if [[ "$OSTYPE" == "darwin"* ]]; then
        sed -i '' "s/your-secret-key-change-in-production/$SECRET_KEY/" envs/.env.local
    else
        sed -i "s/your-secret-key-change-in-production/$SECRET_KEY/" envs/.env.local
    fi
    
    echo "✓ Environment file created"
else
    echo "✓ Environment file already exists"
fi

echo ""
echo "🔨 Building Docker images..."
docker-compose -f docker-compose.local.yml build

echo ""
echo "🚀 Starting services..."
docker-compose -f docker-compose.local.yml up -d

echo ""
echo "⏳ Waiting for database to be ready..."
sleep 10

echo ""
echo "📊 Running database migrations..."
docker-compose -f docker-compose.local.yml exec -T backend python manage.py migrate

echo ""
echo "======================================"
echo "✅ Setup Complete!"
echo "======================================"
echo ""
echo "Your application is now running at:"
echo "  Frontend:  http://localhost:3000"
echo "  Backend:   http://localhost:8000/api/"
echo "  Admin:     http://localhost:8000/admin/"
echo "  API Docs:  http://localhost:8000/api/docs/"
echo ""
echo "To create an admin user, run:"
echo "  docker-compose -f docker-compose.local.yml exec backend python manage.py createsuperuser"
echo ""
echo "To view logs:"
echo "  docker-compose -f docker-compose.local.yml logs -f"
echo ""
echo "To stop the application:"
echo "  docker-compose -f docker-compose.local.yml down"
echo ""
echo "Happy coding! 🎉"
