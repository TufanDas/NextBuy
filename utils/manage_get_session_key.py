# get the session_key for every request
def _get_cart_id(request):
    cart = None
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
        print("The Cart session key is ", cart)
    return cart