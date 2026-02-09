"""
Filters for Recipe model.
"""
import django_filters
from .models import Recipe, Category, Tag


class RecipeFilter(django_filters.FilterSet):
    """
    Filter for Recipe model with multiple filter options.
    """
    # Text search
    search = django_filters.CharFilter(method='filter_search', label='Search')
    
    # Category
    category = django_filters.ModelChoiceFilter(
        queryset=Category.objects.all(),
        field_name='category__slug',
        to_field_name='slug',
        label='Category'
    )
    
    # Tags
    tags = django_filters.ModelMultipleChoiceFilter(
        queryset=Tag.objects.all(),
        field_name='tags__slug',
        to_field_name='slug',
        label='Tags'
    )
    
    # Difficulty
    difficulty = django_filters.ChoiceFilter(
        choices=Recipe.DIFFICULTY_CHOICES,
        label='Difficulty'
    )
    
    # Time ranges
    prep_time_min = django_filters.NumberFilter(
        field_name='prep_time',
        lookup_expr='gte',
        label='Min Prep Time (minutes)'
    )
    prep_time_max = django_filters.NumberFilter(
        field_name='prep_time',
        lookup_expr='lte',
        label='Max Prep Time (minutes)'
    )
    
    cook_time_min = django_filters.NumberFilter(
        field_name='cook_time',
        lookup_expr='gte',
        label='Min Cook Time (minutes)'
    )
    cook_time_max = django_filters.NumberFilter(
        field_name='cook_time',
        lookup_expr='lte',
        label='Max Cook Time (minutes)'
    )
    
    # Servings
    servings_min = django_filters.NumberFilter(
        field_name='servings',
        lookup_expr='gte',
        label='Min Servings'
    )
    servings_max = django_filters.NumberFilter(
        field_name='servings',
        lookup_expr='lte',
        label='Max Servings'
    )
    
    # Author
    author_username = django_filters.CharFilter(
        field_name='author__username',
        lookup_expr='iexact',
        label='Author Username'
    )
    
    # Ordering
    ordering = django_filters.OrderingFilter(
        fields=(
            ('created_at', 'created_at'),
            ('updated_at', 'updated_at'),
            ('views_count', 'views_count'),
            ('prep_time', 'prep_time'),
            ('cook_time', 'cook_time'),
            ('title', 'title'),
        ),
        field_labels={
            'created_at': 'Date Created',
            'updated_at': 'Date Updated',
            'views_count': 'Popularity',
            'prep_time': 'Prep Time',
            'cook_time': 'Cook Time',
            'title': 'Title',
        }
    )
    
    class Meta:
        model = Recipe
        fields = [
            'search',
            'category',
            'tags',
            'difficulty',
            'author_username',
        ]
    
    def filter_search(self, queryset, name, value):
        """
        Custom search filter across multiple fields.
        """
        from django.db.models import Q
        
        return queryset.filter(
            Q(title__icontains=value) |
            Q(description__icontains=value) |
            Q(ingredients__name__icontains=value)
        ).distinct()
