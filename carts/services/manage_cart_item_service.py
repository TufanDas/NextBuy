from store.models import Product

from carts.models import CartItem, Cart

def cart_item_exists_or_not(cart):
    return CartItem.objects.filter(cart=cart).exists()

def get_cart_item(cart):
    return CartItem.objects.filter(cart=cart)

def get_cart_item_by_user(user):
    return CartItem.objects.filter(user=user)

def get_cart_item_by_id(item_id):
    return CartItem.objects.get(id=item_id)

# -------------------------
def get_product(product_id):
    return Product.objects.get(id=product_id)


def get_cart(cart_id):
    return Cart.objects.get(cart_id=cart_id)


def get_cart_item_for_user(product, user, cart_item_id):
    return CartItem.objects.get(
        product=product,
        user=user,
        id=cart_item_id
    )


def get_cart_item_for_guest(product, cart, cart_item_id):
    return CartItem.objects.get(
        product=product,
        cart=cart,
        id=cart_item_id
    )


def decrease_quantity(cart_item):
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
        return "decreased"
    else:
        cart_item.delete()
        return "deleted"


def create_cart_item(product, cart):
    return CartItem.objects.create(
        product=product,
        quantity=1,
        cart=cart
    )
# -------------------------------------
from carts.models import CartItem, Cart
from store.models import Product
from django.shortcuts import get_object_or_404


def get_product(product_id):
    return get_object_or_404(Product, id=product_id)


def get_cart(cart_id):
    return Cart.objects.get(cart_id=cart_id)


def get_cart_item_for_user(product, user, cart_item_id):
    return CartItem.objects.get(
        product=product,
        user=user,
        id=cart_item_id
    )


def get_cart_item_for_guest(product, cart, cart_item_id):
    return CartItem.objects.get(
        product=product,
        cart=cart,
        id=cart_item_id
    )


def delete_cart_item(cart_item):
    cart_item.delete()