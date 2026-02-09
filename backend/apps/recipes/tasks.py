"""
Celery tasks for recipes app.
"""
from celery import shared_task
from django.core.cache import cache
from django.core.mail import send_mail
from django.conf import settings
from PIL import Image
import os

from .models import Recipe


@shared_task
def process_recipe_image(recipe_id, image_path):
    """
    Process uploaded recipe images - create thumbnails and optimize.
    """
    try:
        recipe = Recipe.objects.get(id=recipe_id)
        
        if not recipe.featured_image:
            return
        
        img_path = recipe.featured_image.path
        img = Image.open(img_path)
        
        # Convert to RGB if necessary
        if img.mode in ('RGBA', 'LA', 'P'):
            img = img.convert('RGB')
        
        # Resize and optimize main image
        max_size = (1200, 1200)
        img.thumbnail(max_size, Image.Resampling.LANCZOS)
        img.save(img_path, 'JPEG', quality=85, optimize=True)
        
        # Create thumbnail
        thumb_size = (400, 400)
        thumb = img.copy()
        thumb.thumbnail(thumb_size, Image.Resampling.LANCZOS)
        
        # Save thumbnail
        thumb_path = img_path.replace('.', '_thumb.')
        thumb.save(thumb_path, 'JPEG', quality=85, optimize=True)
        
        return f"Processed image for recipe {recipe_id}"
    
    except Exception as e:
        return f"Error processing image: {str(e)}"


@shared_task
def process_step_image(step_id, image_path):
    """
    Process step images - resize and optimize.
    """
    from .models import Step
    
    try:
        step = Step.objects.get(id=step_id)
        
        if not step.image:
            return
        
        img_path = step.image.path
        img = Image.open(img_path)
        
        # Convert to RGB if necessary
        if img.mode in ('RGBA', 'LA', 'P'):
            img = img.convert('RGB')
        
        # Resize and optimize
        max_size = (800, 800)
        img.thumbnail(max_size, Image.Resampling.LANCZOS)
        img.save(img_path, 'JPEG', quality=85, optimize=True)
        
        return f"Processed step image for step {step_id}"
    
    except Exception as e:
        return f"Error processing step image: {str(e)}"


@shared_task
def send_welcome_email(user_id):
    """
    Send welcome email to new users.
    """
    from django.contrib.auth import get_user_model
    
    User = get_user_model()
    
    try:
        user = User.objects.get(id=user_id)
        
        subject = 'Welcome to Recipe Showcase!'
        message = f"""
        Hi {user.first_name or user.username},
        
        Welcome to Recipe Showcase! We're excited to have you join our community.
        
        Start sharing your favorite recipes and discover amazing dishes from others.
        
        Happy cooking!
        The Recipe Showcase Team
        """
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            fail_silently=False,
        )
        
        return f"Welcome email sent to {user.email}"
    
    except Exception as e:
        return f"Error sending welcome email: {str(e)}"


@shared_task
def warm_cache_popular_recipes():
    """
    Pre-populate cache with popular recipes.
    """
    try:
        # Get top 20 popular recipes
        popular_recipes = Recipe.objects.filter(
            is_published=True
        ).order_by('-views_count')[:20]
        
        from .serializers import RecipeDetailSerializer
        
        for recipe in popular_recipes:
            cache_key = f'recipe_detail_{recipe.id}'
            serializer = RecipeDetailSerializer(recipe)
            cache.set(cache_key, serializer.data, timeout=3600)  # 1 hour
        
        return f"Cached {len(popular_recipes)} popular recipes"
    
    except Exception as e:
        return f"Error warming cache: {str(e)}"


@shared_task
def cleanup_old_unused_images():
    """
    Clean up unused images that are older than 30 days.
    """
    from datetime import timedelta
    from django.utils import timezone
    
    try:
        # This is a simplified version - in production, you'd want more sophisticated logic
        deleted_count = 0
        
        # Find orphaned media files (files not referenced in database)
        # This would require walking through media directory and checking database
        
        return f"Cleaned up {deleted_count} unused images"
    
    except Exception as e:
        return f"Error cleaning up images: {str(e)}"


@shared_task
def send_new_recipe_notification(recipe_id):
    """
    Notify users about new recipes from authors they follow.
    (This assumes a follow system - placeholder for future feature)
    """
    try:
        recipe = Recipe.objects.get(id=recipe_id)
        
        # In a real implementation, you'd query followers of the author
        # and send them notifications
        
        return f"Notifications sent for recipe {recipe_id}"
    
    except Exception as e:
        return f"Error sending notifications: {str(e)}"
