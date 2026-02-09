"""
Views for Recipe app.
"""
from rest_framework import generics, viewsets, status, filters
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated, AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from django.core.cache import cache
from django.db.models import Q, Count, Avg

from .models import Category, Tag, Recipe, Rating, Favorite
from .serializers import (
    CategorySerializer,
    TagSerializer,
    RecipeListSerializer,
    RecipeDetailSerializer,
    RatingSerializer,
    FavoriteSerializer,
)
from .permissions import IsOwnerOrReadOnly
from .filters import RecipeFilter


class CategoryListView(generics.ListAPIView):
    """
    List all categories with recipe counts.
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        # Try to get from cache
        cache_key = 'categories_list'
        categories = cache.get(cache_key)
        
        if categories is None:
            categories = super().get_queryset()
            cache.set(cache_key, categories, timeout=3600)  # 1 hour
        
        return categories


class TagListView(generics.ListAPIView):
    """
    List all tags.
    """
    queryset = Tag.objects.all()
    serializer_class = TagSerializer
    permission_classes = [AllowAny]


class RecipeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Recipe CRUD operations.
    """
    queryset = Recipe.objects.filter(is_published=True).select_related(
        'author', 'category'
    ).prefetch_related('tags', 'ingredients', 'steps', 'ratings')
    permission_classes = [IsAuthenticatedOrReadOnly, IsOwnerOrReadOnly]
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = RecipeFilter
    search_fields = ['title', 'description', 'ingredients__name']
    ordering_fields = ['created_at', 'views_count', 'prep_time', 'cook_time']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return RecipeListSerializer
        return RecipeDetailSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # If user is authenticated, show their unpublished recipes too
        if self.request.user.is_authenticated:
            queryset = Recipe.objects.filter(
                Q(is_published=True) | Q(author=self.request.user)
            ).select_related('author', 'category').prefetch_related(
                'tags', 'ingredients', 'steps', 'ratings'
            )
        
        return queryset
    
    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve recipe and increment view count.
        """
        instance = self.get_object()
        
        # Increment view count
        Recipe.objects.filter(id=instance.id).update(views_count=instance.views_count + 1)
        
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    def perform_create(self, serializer):
        """
        Create recipe with current user as author.
        """
        serializer.save(author=self.request.user)
    
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def favorite(self, request, slug=None):
        """
        Toggle favorite status for a recipe.
        """
        recipe = self.get_object()
        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            recipe=recipe
        )
        
        if not created:
            favorite.delete()
            return Response({
                'favorited': False,
                'message': 'Recipe removed from favorites'
            })
        
        return Response({
            'favorited': True,
            'message': 'Recipe added to favorites'
        })
    
    @action(detail=True, methods=['post', 'put', 'patch'], permission_classes=[IsAuthenticated])
    def rate(self, request, slug=None):
        """
        Rate a recipe.
        """
        recipe = self.get_object()
        
        # Prevent authors from rating their own recipes
        if recipe.author == request.user:
            return Response(
                {'error': 'You cannot rate your own recipe'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = RatingSerializer(data=request.data)
        if serializer.is_valid():
            rating, created = Rating.objects.update_or_create(
                user=request.user,
                recipe=recipe,
                defaults={
                    'rating': serializer.validated_data['rating'],
                    'review': serializer.validated_data.get('review', '')
                }
            )
            
            return Response(
                RatingSerializer(rating).data,
                status=status.HTTP_201_CREATED if created else status.HTTP_200_OK
            )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def popular(self, request):
        """
        Get popular recipes (most viewed).
        """
        recipes = self.get_queryset().order_by('-views_count')[:12]
        serializer = self.get_serializer(recipes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def trending(self, request):
        """
        Get trending recipes (most rated recently).
        """
        from datetime import timedelta
        from django.utils import timezone
        
        recent_date = timezone.now() - timedelta(days=7)
        recipes = self.get_queryset().filter(
            created_at__gte=recent_date
        ).annotate(
            rating_count=Count('ratings')
        ).order_by('-rating_count')[:12]
        
        serializer = self.get_serializer(recipes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def my_recipes(self, request):
        """
        Get current user's recipes.
        """
        recipes = Recipe.objects.filter(author=request.user).select_related(
            'category'
        ).prefetch_related('tags')
        
        # Apply pagination
        page = self.paginate_queryset(recipes)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(recipes, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def favorites(self, request):
        """
        Get current user's favorite recipes.
        """
        favorites = Favorite.objects.filter(user=request.user).select_related('recipe')
        recipes = [fav.recipe for fav in favorites]
        
        # Apply pagination
        page = self.paginate_queryset(recipes)
        if page is not None:
            serializer = RecipeListSerializer(page, many=True, context={'request': request})
            return self.get_paginated_response(serializer.data)
        
        serializer = RecipeListSerializer(recipes, many=True, context={'request': request})
        return Response(serializer.data)


class RecipeByCategoryView(generics.ListAPIView):
    """
    List recipes by category.
    """
    serializer_class = RecipeListSerializer
    permission_classes = [AllowAny]
    
    def get_queryset(self):
        category_slug = self.kwargs['slug']
        return Recipe.objects.filter(
            category__slug=category_slug,
            is_published=True
        ).select_related('author', 'category').prefetch_related('tags')


class RecipeSearchView(generics.ListAPIView):
    """
    Search recipes with advanced filters.
    """
    serializer_class = RecipeListSerializer
    permission_classes = [AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_class = RecipeFilter
    search_fields = ['title', 'description', 'ingredients__name']
    
    def get_queryset(self):
        return Recipe.objects.filter(is_published=True).select_related(
            'author', 'category'
        ).prefetch_related('tags')
