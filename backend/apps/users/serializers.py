"""
Serializers for User model.
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""
    
    full_name = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'full_name',
            'bio',
            'avatar',
            'website',
            'location',
            'date_joined',
        ]
        read_only_fields = ['id', 'date_joined']


class UserProfileSerializer(serializers.ModelSerializer):
    """Detailed serializer for user profile."""
    
    full_name = serializers.ReadOnlyField()
    recipe_count = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = [
            'id',
            'username',
            'email',
            'first_name',
            'last_name',
            'full_name',
            'bio',
            'avatar',
            'website',
            'location',
            'email_notifications',
            'recipe_count',
            'date_joined',
        ]
        read_only_fields = ['id', 'date_joined', 'recipe_count']
    
    def get_recipe_count(self, obj):
        """Get count of user's recipes."""
        return obj.recipes.filter(is_published=True).count()


class UserUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating user profile."""
    
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'bio',
            'avatar',
            'website',
            'location',
            'email_notifications',
        ]
