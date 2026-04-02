from store.models import Product
from category.models import Category
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404


# Get products with optional category filter + pagination
def get_products(category_slug=None, page=None, per_page=6):
    
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = Product.objects.filter(category=category, is_available=True)
    else:
        products = Product.objects.filter(is_available=True).order_by('id')

    # pagination
    paginator = Paginator(products, per_page)
    paged_products = paginator.get_page(page)

    return {
        "products": paged_products,
        "product_count": products.count()
    }