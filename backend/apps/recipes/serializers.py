"""
Serializers for Recipe models.
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model

from .models import Category, Tag, Recipe, Ingredient, Step, Rating, Favorite

User = get_user_model()


class CategorySerializer(serializers.ModelSerializer):
    """Serializer for Category."""
    
    recipe_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'icon', 'recipe_count']
        read_only_fields = ['id', 'slug']
    
    def get_recipe_count(self, obj):
        return obj.recipes.filter(is_published=True).count()


class TagSerializer(serializers.ModelSerializer):
    """Serializer for Tag."""
    
    class Meta:
        model = Tag
        fields = ['id', 'name', 'slug']
        read_only_fields = ['id', 'slug']


class IngredientSerializer(serializers.ModelSerializer):
    """Serializer for Ingredient."""
    
    class Meta:
        model = Ingredient
        fields = ['id', 'name', 'amount', 'unit', 'order']
        read_only_fields = ['id']


class StepSerializer(serializers.ModelSerializer):
    """Serializer for Step."""
    
    class Meta:
        model = Step
        fields = ['id', 'order', 'instruction', 'image']
        read_only_fields = ['id']


class RatingSerializer(serializers.ModelSerializer):
    """Serializer for Rating."""
    
    user = serializers.StringRelatedField(read_only=True)
    user_id = serializers.IntegerField(source='user.id', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Rating
        fields = ['id', 'user', 'user_id', 'username', 'rating', 'review', 'created_at', 'updated_at']
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']


class RecipeListSerializer(serializers.ModelSerializer):
    """Serializer for recipe list view."""
    
    author = serializers.StringRelatedField(read_only=True)
    author_username = serializers.CharField(source='author.username', read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    average_rating = serializers.FloatField(read_only=True)
    total_time = serializers.IntegerField(read_only=True)
    is_favorited = serializers.SerializerMethodField()
    
    class Meta:
        model = Recipe
        fields = [
            'id',
            'title',
            'slug',
            'description',
            'author',
            'author_username',
            'category',
            'tags',
            'prep_time',
            'cook_time',
            'total_time',
            'servings',
            'difficulty',
            'featured_image',
            'average_rating',
            'views_count',
            'is_favorited',
            'created_at',
        ]
    
    def get_is_favorited(self, obj):
        """Check if recipe is favorited by current user."""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, recipe=obj).exists()
        return False


class RecipeDetailSerializer(serializers.ModelSerializer):
    """Serializer for recipe detail view."""
    
    author = serializers.StringRelatedField(read_only=True)
    author_username = serializers.CharField(source='author.username', read_only=True)
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False
    )
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        source='tags',
        write_only=True,
        required=False
    )
    ingredients = IngredientSerializer(many=True, required=False)
    steps = StepSerializer(many=True, required=False)
    ratings = RatingSerializer(many=True, read_only=True)
    average_rating = serializers.FloatField(read_only=True)
    total_time = serializers.IntegerField(read_only=True)
    is_favorited = serializers.SerializerMethodField()
    user_rating = serializers.SerializerMethodField()
    
    class Meta:
        model = Recipe
        fields = [
            'id',
            'title',
            'slug',
            'description',
            'author',
            'author_username',
            'category',
            'category_id',
            'tags',
            'tag_ids',
            'prep_time',
            'cook_time',
            'total_time',
            'servings',
            'difficulty',
            'featured_image',
            'ingredients',
            'steps',
            'ratings',
            'average_rating',
            'user_rating',
            'views_count',
            'is_favorited',
            'is_published',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'slug', 'author', 'views_count', 'created_at', 'updated_at']
    
    def get_is_favorited(self, obj):
        """Check if recipe is favorited by current user."""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return Favorite.objects.filter(user=request.user, recipe=obj).exists()
        return False
    
    def get_user_rating(self, obj):
        """Get current user's rating for this recipe."""
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            rating = Rating.objects.filter(user=request.user, recipe=obj).first()
            if rating:
                return RatingSerializer(rating).data
        return None
    
    def create(self, validated_data):
        """Create recipe with ingredients and steps."""
        ingredients_data = validated_data.pop('ingredients', [])
        steps_data = validated_data.pop('steps', [])
        tags_data = validated_data.pop('tags', [])
        
        recipe = Recipe.objects.create(**validated_data)
        
        # Add tags
        recipe.tags.set(tags_data)
        
        # Create ingredients
        for ingredient_data in ingredients_data:
            Ingredient.objects.create(recipe=recipe, **ingredient_data)
        
        # Create steps
        for step_data in steps_data:
            Step.objects.create(recipe=recipe, **step_data)
        
        return recipe
    
    def update(self, instance, validated_data):
        """Update recipe with ingredients and steps."""
        ingredients_data = validated_data.pop('ingredients', None)
        steps_data = validated_data.pop('steps', None)
        tags_data = validated_data.pop('tags', None)
        
        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Update tags
        if tags_data is not None:
            instance.tags.set(tags_data)
        
        # Update ingredients
        if ingredients_data is not None:
            instance.ingredients.all().delete()
            for ingredient_data in ingredients_data:
                Ingredient.objects.create(recipe=instance, **ingredient_data)
        
        # Update steps
        if steps_data is not None:
            instance.steps.all().delete()
            for step_data in steps_data:
                Step.objects.create(recipe=instance, **step_data)
        
        return instance


class FavoriteSerializer(serializers.ModelSerializer):
    """Serializer for Favorite."""
    
    recipe = RecipeListSerializer(read_only=True)
    
    class Meta:
        model = Favorite
        fields = ['id', 'recipe', 'created_at']
        read_only_fields = ['id', 'created_at']
