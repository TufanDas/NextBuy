from django.db import models  # Import Django's model base class to define database models
from django.urls import reverse

# Create your models here.
class Category(models.Model):
    """
    This model represents a product category (e.g., Electronics, Clothing, etc.)
    """

    # A CharField to store the name of the category
    # max_length=100 means it can hold up to 100 characters
    # unique=True ensures no two categories can have the same name
    category_name = models.CharField(max_length=100, unique=True)

    # Slug field for SEO-friendly URLs, also unique to prevent conflicts in URLs
    slug = models.SlugField(max_length=100, unique=True)

    # Optional description of the category
    # blank=True allows this field to be left empty in forms (optional input)
    description = models.CharField(max_length=255, blank=True)

    # Image field for the category (e.g., icon or banner)
    # upload_to specifies the folder path within MEDIA_ROOT where images are stored
    # blank=True means uploading an image is optional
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
