from ..models import CartItem

def cart_item_exists_or_not(cart):
    return CartItem.objects.filter(cart=cart).exists()

def get_cart_item(cart):
    return CartItem.objects.filter(cart=cart)

def get_cart_item_by_user(user):
    return CartItem.objects.filter(user=user)

def get_cart_item_by_id(item_id):
    return CartItem.objects.get(id=item_id)

