"""
Recipe models.
"""
from django.db import models
from django.contrib.auth import get_user_model
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.translation import gettext_lazy as _

User = get_user_model()


class Category(models.Model):
    """Recipe category."""
    
    name = models.CharField(_('name'), max_length=100, unique=True)
    slug = models.SlugField(_('slug'), max_length=100, unique=True, blank=True)
    description = models.TextField(_('description'), blank=True)
    icon = models.CharField(_('icon'), max_length=50, blank=True, help_text=_('Icon class or emoji'))
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = _('category')
        verbose_name_plural = _('categories')
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Tag(models.Model):
    """Recipe tag."""
    
    name = models.CharField(_('name'), max_length=50, unique=True)
    slug = models.SlugField(_('slug'), max_length=50, unique=True, blank=True)
    
    class Meta:
        verbose_name = _('tag')
        verbose_name_plural = _('tags')
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Recipe(models.Model):
    """Main recipe model."""
    
    DIFFICULTY_CHOICES = [
        ('easy', _('Easy')),
        ('medium', _('Medium')),
        ('hard', _('Hard')),
    ]
    
    # Basic info
    title = models.CharField(_('title'), max_length=200)
    slug = models.SlugField(_('slug'), max_length=200, unique=True, blank=True)
    description = models.TextField(_('description'))
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='recipes',
        verbose_name=_('author')
    )
    
    # Classification
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        related_name='recipes',
        verbose_name=_('category')
    )
    tags = models.ManyToManyField(
        Tag,
        related_name='recipes',
        blank=True,
        verbose_name=_('tags')
    )
    
    # Recipe details
    prep_time = models.PositiveIntegerField(
        _('preparation time'),
        help_text=_('Time in minutes')
    )
    cook_time = models.PositiveIntegerField(
        _('cooking time'),
        help_text=_('Time in minutes')
    )
    servings = models.PositiveIntegerField(
        _('servings'),
        default=4,
        validators=[MinValueValidator(1)]
    )
    difficulty = models.CharField(
        _('difficulty'),
        max_length=10,
        choices=DIFFICULTY_CHOICES,
        default='medium'
    )
    
    # Images
    featured_image = models.ImageField(
        _('featured image'),
        upload_to='recipes/%Y/%m/',
        blank=True,
        null=True
    )
    
    # Status
    is_published = models.BooleanField(_('published'), default=True)
    
    # Stats
    views_count = models.PositiveIntegerField(_('views count'), default=0)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('recipe')
        verbose_name_plural = _('recipes')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['slug']),
            models.Index(fields=['is_published']),
        ]
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            # Ensure unique slug
            original_slug = self.slug
            counter = 1
            while Recipe.objects.filter(slug=self.slug).exists():
                self.slug = f"{original_slug}-{counter}"
                counter += 1
        super().save(*args, **kwargs)
    
    @property
    def total_time(self):
        """Total time to prepare the recipe."""
        return self.prep_time + self.cook_time
    
    @property
    def average_rating(self):
        """Calculate average rating."""
        ratings = self.ratings.all()
        if ratings:
            return sum(r.rating for r in ratings) / len(ratings)
        return 0


class Ingredient(models.Model):
    """Recipe ingredient."""
    
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='ingredients',
        verbose_name=_('recipe')
    )
    name = models.CharField(_('name'), max_length=200)
    amount = models.CharField(_('amount'), max_length=50)
    unit = models.CharField(_('unit'), max_length=50, blank=True)
    order = models.PositiveIntegerField(_('order'), default=0)
    
    class Meta:
        verbose_name = _('ingredient')
        verbose_name_plural = _('ingredients')
        ordering = ['order', 'id']
    
    def __str__(self):
        return f"{self.amount} {self.unit} {self.name}".strip()


class Step(models.Model):
    """Recipe step."""
    
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='steps',
        verbose_name=_('recipe')
    )
    order = models.PositiveIntegerField(_('order'))
    instruction = models.TextField(_('instruction'))
    image = models.ImageField(
        _('image'),
        upload_to='steps/%Y/%m/',
        blank=True,
        null=True
    )
    
    class Meta:
        verbose_name = _('step')
        verbose_name_plural = _('steps')
        ordering = ['order']
        unique_together = ['recipe', 'order']
    
    def __str__(self):
        return f"Step {self.order}: {self.instruction[:50]}"


class Rating(models.Model):
    """Recipe rating."""
    
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='ratings',
        verbose_name=_('recipe')
    )
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='ratings',
        verbose_name=_('user')
    )
    rating = models.PositiveIntegerField(
        _('rating'),
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    review = models.TextField(_('review'), blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = _('rating')
        verbose_name_plural = _('ratings')
        unique_together = ['recipe', 'user']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.recipe.title}: {self.rating}/5"


class Favorite(models.Model):
    """User's favorite recipes."""
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='favorites',
        verbose_name=_('user')
    )
    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE,
        related_name='favorited_by',
        verbose_name=_('recipe')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = _('favorite')
        verbose_name_plural = _('favorites')
        unique_together = ['user', 'recipe']
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.recipe.title}"
