from ..models import Cart

# get the session_key for every request
def _cart_id(request):
    cart = None
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
        print("The Cart session key is ", cart)
    return cart

def get_cart(cart_id):
    cart = Cart.objects.get(cart_id=cart_id)
    return cart


# ---------------------------------------
from carts.models import Cart, CartItem
from django.core.exceptions import ObjectDoesNotExist


def get_cart(cart_id):
    return Cart.objects.get(cart_id=cart_id)


def get_cart_items(user=None, cart=None):
    """
    Get cart items based on user or session cart
    """
    if user:
        return CartItem.objects.filter(user=user, is_active=True)
    else:
        return CartItem.objects.filter(cart=cart, is_active=True)


def calculate_cart_totals(cart_items):
    """
    Calculate total, quantity, tax, grand total
    """
    total = 0
    quantity = 0

    for item in cart_items:
        total += (item.product.price * item.quantity)
        quantity += item.quantity

    tax = (total * 2) / 100
    grand_total = total + tax

    return {
        "total": total,
        "quantity": quantity,
        "tax": tax,
        "grand_total": grand_total
    }

# ------------------------------------------
def get_cart(cart_id):
    return Cart.objects.get(cart_id=cart_id)

def get_cart_items(user=None, cart=None):
    if user:
        return CartItem.objects.filter(user=user, is_active=True)
    else:
        return CartItem.objects.filter(cart=cart, is_active=True)


def calculate_cart_totals(cart_items):
    total = 0
    quantity = 0

    for item in cart_items:
        total += (item.product.price * item.quantity)
        quantity += item.quantity

    tax = (total * 2) / 100
    grand_total = total + tax

    return {
        "total": total,
        "quantity": quantity,
        "tax": tax,
        "grand_total": grand_total
    }