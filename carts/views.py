from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render,redirect
from store.models import Product, Variation
from .models import Cart,CartItem
from django.core.exceptions import ObjectDoesNotExist

def _cart_id(request):
    cart = None
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart

#  add to the cart againt a single product by id
def add_cart(request, product_id):
    
    product_variation = []

    # get the current product by id
    product = Product.objects.get(id=product_id)
    
    if request.method == 'POST': # for post request
        print(f"The POST request is ---> {request.POST} ")
        
        for item in request.POST:
            # extract the data from the post request as key value
            print(f"Key value in post request:-> {item}:{request.POST[item]}")
            key  = item
            value = request.POST[key].strip()
            try:
                variation = Variation.objects.get(product=product, variation_category__iexact=key, variation_value__iexact=value)
                product_variation.append(variation)
            except:
                pass
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
    except Cart.DoesNotExist:
        cart = Cart.objects.create(
            cart_id = _cart_id(request),
        )
    cart.save()

    is_cart_item_exists = CartItem.objects.filter(product=product, cart=cart).exists()
    # try:
    if is_cart_item_exists:
        cart_item = CartItem.objects.create(product=product,quantity=1, cart=cart)
        if len(product_variation) > 0 :
            cart_item.variations.clear()
            for item in product_variation:
                cart_item.variations.add(item)
        # cart_item.quantity += 1
        cart_item.save()
    else:
        cart_item = CartItem.objects.create(
            product = product,
            quantity = 1,
            cart = cart,
        ) 

        if len(product_variation) > 0 :
            cart_item.variations.clear()
            for item in product_variation:
                cart_item.variations.add(item)
        cart_item.save() 
    return redirect('cart')

def subtract_cart(request, product_id):
    product = Product.objects.get(id=product_id)
    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
    except Cart.DoesNotExist:
        cart = Cart.objects.create(
            cart_id = _cart_id(request),
        )
    cart.save()

    try:
        cart_item = CartItem.objects.get(product=product,cart=cart)
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    except CartItem.DoesNotExist:
        cart_item = CartItem.objects.create(
            product = product,
            quantity = 1,
            cart = cart,
        ) 
        cart_item.save() 
    return redirect('cart')


def remove_cart_item(request, product_id):
    cart = Cart.objects.get(cart_id = _cart_id(request))
    product = get_object_or_404(Product, id=product_id)
    cart_item = CartItem.objects.get(product=product, cart=cart)
    cart_item.delete()
    return redirect('cart')


# Create your views here.
def cart(request):
    total = 0
    qunatity = 0
    tax = 0
    grand_total = 0
    cart_items = []

    try:
        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)

        for cart_item in cart_items:
            total += (cart_item.product.price * cart_item.quantity)
            qunatity += cart_item.quantity

        tax = (total * 2) / 100
        grand_total = total + tax

    except ObjectDoesNotExist:
        pass

    context = {
        'total': total,
        'quantity': qunatity,
        'cart_items': cart_items,
        'tax': tax,
        'grand_total': grand_total
    }

    return render(request, 'store/cart.html', context)


# def cart(request):
#     try:
#         total = 0
#         qunatity = 0
#         cart = Cart.objects.get(cart_id=_cart_id(request))
#         cart_items = CartItem.objects.filter(cart=cart, is_active=True)
#         for cart_item in cart_items:
#             total += (cart_item.product.price * cart_item.quantity)
#             qunatity += cart_item.quantity
#         tax = (total * 2)/100
#         grand_total = total+tax
    
#     except ObjectDoesNotExist:
#         pass

#     context = {
#         'total' : total,
#         'quantity' : qunatity,
#         'cart_items' : cart_items,
#         'tax' : tax,
#         'grand_total' : grand_total
#     }
#     return render(request,'store/cart.html', context)
    