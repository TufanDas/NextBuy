from django.db import models  # Import Django's model base class to define database models
from django.urls import reverse

# Create your models here.
class Category(models.Model):

    category_name = models.CharField(max_length=100, unique=True)

    # Slug field for SEO-friendly URLs, also unique to prevent conflicts in URLs
    slug = models.SlugField(max_length=100, unique=True)

    # Optional description of the category
    description = models.CharField(max_length=255, blank=True)

    # upload_to specifies the folder path within MEDIA_ROOT where images are stored
    cat_image = models.ImageField(upload_to='category_images/', blank=True)

    class Meta:
        # Human-readable singular name (overrides the default "Category")
        verbose_name = 'category'
        
        # Plural name shown in the Django admin
        verbose_name_plural = 'categories'

    def get_url(self):
        return reverse('products_by_category', args=[self.slug])

    def __str__(self):
        # This defines how the object will be represented as a string
        # Useful in the Django admin and shell
        return self.category_name  # Return the name of the category for easy identification
