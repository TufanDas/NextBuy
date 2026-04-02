from store.models import Product
from django.db.models import Q


def search_products(keyword):
    """
    Search products by keyword (name + description)
    """

    if not keyword:
        return {
            "products": Product.objects.none(),
            "product_count": 0
        }

    products = Product.objects.filter(
        Q(description__icontains=keyword) |
        Q(product_name__icontains=keyword)
    ).order_by('-created_date')

    return {
        "products": products,
        "product_count": products.count()
    }