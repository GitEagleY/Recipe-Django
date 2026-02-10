# 🚀 Quick Start Guide

## Complete Recipe Showcase Platform - Ready to Run!

This project includes a **fully functional** Django backend and React frontend.

---

## 📦 What's Included

### Backend (Django)
- ✅ Complete REST API
- ✅ User authentication (JWT)
- ✅ Recipe CRUD operations
- ✅ Categories, tags, ratings, favorites
- ✅ Celery for async tasks
- ✅ Redis caching
- ✅ PostgreSQL database
- ✅ Image processing

### Frontend (React)
- ✅ Modern React 18 with hooks
- ✅ Tailwind CSS styling
- ✅ Complete UI components
- ✅ All pages implemented
- ✅ Form validation
- ✅ Responsive design
- ✅ Authentication flow
- ✅ Recipe creation/editing

---

## 🏃 Running the Application

### Option 1: Quick Start Script (Recommended)
```bash
chmod +x quickstart.sh
./quickstart.sh
```

This will:
1. Set up environment variables
2. Build Docker images
3. Start all services
4. Run database migrations

### Option 2: Manual Docker Compose
```bash
# 1. Create environment file
cp envs/.env.local.example envs/.env.local

# 2. Edit .env.local and set SECRET_KEY
nano envs/.env.local

# 3. Start all services
docker-compose -f docker-compose.local.yml up --build
```

---

## 🌐 Access the Application

Once running, visit:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/
- **API Docs**: http://localhost:8000/api/docs/

---

## 👤 Create Admin User

```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py createsuperuser
```

Follow the prompts to create your admin account.

---

## 📝 Create Your First Recipe

1. Go to http://localhost:3000
2. Click "Sign Up" and create an account
3. Click "Create Recipe"
4. Fill in the form:
   - Add title and description
   - Select category and difficulty
   - Add ingredients (click "Add Ingredient" for more)
   - Add cooking steps (click "Add Step" for more)
   - Set prep time, cook time, and servings
5. Click "Create Recipe"

---

## 🛠️ Development Commands

### View Logs
```bash
docker-compose -f docker-compose.local.yml logs -f
```

### Restart a Service
```bash
docker-compose -f docker-compose.local.yml restart backend
```

### Access Django Shell
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py shell
```

### Access Database
```bash
docker-compose -f docker-compose.local.yml exec db psql -U postgres -d recipe_db
```

### Stop All Services
```bash
docker-compose -f docker-compose.local.yml down
```

---

## 🎨 Frontend Development

### Install Dependencies (if not using Docker)
```bash
cd frontend
npm install
```

### Start Frontend Dev Server
```bash
cd frontend
npm run dev
```

### Build for Production
```bash
cd frontend
npm run build
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Find and kill process on port 8000
lsof -i :8000
kill -9 <PID>

# Or use different port in .env.local
```

### Database Connection Issues
```bash
# Restart database
docker-compose -f docker-compose.local.yml restart db

# Check database logs
docker-compose -f docker-compose.local.yml logs db
```

### Frontend Not Loading
```bash
# Clear node modules and reinstall
cd frontend
rm -rf node_modules
npm install
```

### Migrations Not Applied
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py migrate
```

---

## 📚 Next Steps

1. **Read the Documentation**:
   - `README.md` - Project overview
   - `SETUP_GUIDE.md` - Detailed setup instructions
   - `FRONTEND_COMPLETE.md` - Frontend documentation
   - `PROJECT_SUMMARY.md` - Feature summary

2. **Explore the Code**:
   - Backend: `backend/apps/`
   - Frontend: `frontend/src/`

3. **Customize**:
   - Update colors in `frontend/tailwind.config.js`
   - Add new categories via admin panel
   - Modify recipe models as needed

4. **Deploy**:
   - See `ROADMAP.md` for deployment guide
   - Use `docker-compose.prod.yml` for production

---

## ✅ Verification Checklist

After starting the application:

- [ ] Can access frontend at http://localhost:3000
- [ ] Can access backend API at http://localhost:8000/api/
- [ ] Can create a new user account
- [ ] Can log in successfully
- [ ] Can create a new recipe
- [ ] Can view recipe details
- [ ] Can browse all recipes
- [ ] Can filter recipes by category
- [ ] Can search for recipes

---

## 🎯 Demo Data

Want to populate with demo data? Use the Django admin:

1. Go to http://localhost:8000/admin/
2. Log in with superuser credentials
3. Add categories (Breakfast, Lunch, Dinner, Dessert, etc.)
4. Add tags (Vegetarian, Vegan, Quick, Healthy, etc.)

Or create via Django shell:
```bash
docker-compose -f docker-compose.local.yml exec backend python manage.py shell
```

```python
from apps.recipes.models import Category, Tag

# Create categories
Category.objects.create(name='Breakfast', description='Morning meals')
Category.objects.create(name='Lunch', description='Midday meals')
Category.objects.create(name='Dinner', description='Evening meals')
Category.objects.create(name='Dessert', description='Sweet treats')

# Create tags
Tag.objects.create(name='Vegetarian')
Tag.objects.create(name='Vegan')
Tag.objects.create(name='Quick')
Tag.objects.create(name='Healthy')
```

---

## 💡 Tips

- Use Chrome DevTools to debug frontend issues
- Check Django admin for database inspection
- Use API docs at /api/docs/ to test endpoints
- Redis Commander can help debug cache issues
- Celery Flower for monitoring async tasks

---

## 🆘 Need Help?

1. Check the documentation files
2. Review the error logs
3. Ensure all services are running
4. Verify environment variables are set correctly

---

## 🎉 You're Ready!

Everything is configured and ready to go. Start building your recipe community!

Happy cooking! 👨‍🍳
