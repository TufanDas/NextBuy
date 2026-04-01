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