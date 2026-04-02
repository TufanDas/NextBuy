from store.models import Product, ReviewRating, ProductGallery
from carts.models import CartItem
from orders.models import OrderProduct


def get_product_details(category_slug, product_slug):
    """
    Get single product using category + product slug
    """
    return Product.objects.get(
        category__slug=category_slug,
        slug=product_slug
    )


def is_product_in_cart(cart_id, product):
    """
    Check if product is in cart
    """
    return CartItem.objects.filter(
        cart__cart_id=cart_id,
        product=product
    ).exists()


def is_product_ordered_by_user(user, product):
    """
    Check if user already ordered this product
    """
    if not user.is_authenticated:
        return None

    return OrderProduct.objects.filter(
        user=user,
        product_id=product.id
    ).exists()


def get_product_reviews(product):
    """
    Get approved reviews
    """
    return ReviewRating.objects.filter(
        product_id=product.id,
        status=True
    )


def get_product_gallery(product):
    """
    Get product gallery images
    """
    return ProductGallery.objects.filter(
        product_id=product.id
    )


def get_full_product_context(user, cart_id, category_slug, product_slug):
    """
    Main service to combine everything
    """

    product = get_product_details(category_slug, product_slug)

    return {
        "single_product": product,
        "in_cart": is_product_in_cart(cart_id, product),
        "ordered_product": is_product_ordered_by_user(user, product),
        "reviews": get_product_reviews(product),
        "product_gallery": get_product_gallery(product),
    }