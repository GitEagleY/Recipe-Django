"""
URL configuration for recipes app.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

app_name = 'recipes'

router = DefaultRouter()
router.register(r'', views.RecipeViewSet, basename='recipe')

urlpatterns = [
    # Categories and Tags
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('tags/', views.TagListView.as_view(), name='tag-list'),
    path('categories/<slug:slug>/', views.RecipeByCategoryView.as_view(), name='recipes-by-category'),
    
    # Search
    path('search/', views.RecipeSearchView.as_view(), name='recipe-search'),
    
    # Recipe ViewSet routes
    path('', include(router.urls)),
]
