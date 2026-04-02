from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render,redirect
from store.models import Product, Variation
from .models import Cart,CartItem
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.auth.decorators import login_required

from carts import services as cart_service
from django.shortcuts import redirect

from django.shortcuts import render
from django.core.exceptions import ObjectDoesNotExist

# get the session_key for every request
def _cart_id(request):
    cart = None
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
        print("The Cart session key is ", cart)
    return cart


# #  this is ole no longer need to use because of logged in user cart handling
# def add_cart(request, product_id):
#     product = Product.objects.get(id=product_id)
#     product_variation = []

#     if request.method == 'POST':
#         for item in request.POST:
#             key = item
#             value = request.POST[key].strip()
#             if key in ['csrfmiddlewaretoken', '']:  # Skip irrelevant keys if needed
#                 continue
#             try:
#                 variation = Variation.objects.get(
#                     product=product,
#                     variation_category__iexact=key,
#                     variation_value__iexact=value
#                 )
#                 product_variation.append(variation)
#             except Variation.DoesNotExist:
#                 pass  # Or handle error as needed

#     # Get or create cart
#     try:
#         cart = Cart.objects.get(cart_id=_cart_id(request))
#     except Cart.DoesNotExist:
#         cart = Cart.objects.create(cart_id=_cart_id(request))
#     cart.save()

#     # Check if any cart item exists for this product in this cart
#     existing_cart_items = CartItem.objects.filter(product=product, cart=cart)

#     if existing_cart_items.exists():
#         # Convert incoming variations to a sorted tuple of IDs for reliable comparison
#         incoming_var_ids = tuple(sorted([var.id for var in product_variation]))

#         for cart_item in existing_cart_items:
#             existing_var_ids = tuple(sorted([var.id for var in cart_item.variations.all()]))

#             if incoming_var_ids == existing_var_ids:
#                 # Matching variation set found → increase quantity
#                 cart_item.quantity += 1
#                 cart_item.save()
#                 return redirect('cart')

#         # No match found → create new cart item
#         new_item = CartItem.objects.create(product=product, quantity=1, cart=cart)
#         if product_variation:
#             new_item.variations.add(*product_variation)
#         new_item.save()

#     else:
#         # No cart items for this product yet → create first one
#         cart_item = CartItem.objects.create(product=product, quantity=1, cart=cart)
#         if product_variation:
#             cart_item.variations.add(*product_variation)
#         cart_item.save()

#     return redirect('cart')



# - button to decrease the cart item quantity by 1 and if the quantity is 0 then delete the cart item
def subtract_cart(request, product_id, cart_item_id):
    product = cart_service.manage_cart_item_service.get_product(product_id)

    try:
        if request.user.is_authenticated:
            cart_item = cart_service.manage_cart_item_service.get_cart_item_for_user(
                product=product,
                user=request.user,
                cart_item_id=cart_item_id
            )
        else:
            cart = cart_service.manage_cart_item_service.get_cart(_cart_id(request))

            cart_item = cart_service.manage_cart_item_service.get_cart_item_for_guest(
                product=product,
                cart=cart,
                cart_item_id=cart_item_id
            )

        cart_service.manage_cart_item_service.decrease_quantity(cart_item)

    except Exception:
        # fallback create
        cart = cart_service.manage_cart_item_service.get_cart(_cart_id(request))

        cart_service.manage_cart_item_service.create_cart_item(
            product=product,
            cart=cart
        )
    return redirect('cart')

# def subtract_cart(request, product_id, cart_item_id):
#     product = Product.objects.get(id=product_id)

#     try:
#         if request.user.is_authenticated:  
#             cart_item = CartItem.objects.get(product=product, user=request.user, id=cart_item_id)
#         else:
#             cart = Cart.objects.get(cart_id=_cart_id(request))
#             cart_item = CartItem.objects.get(product=product,cart=cart, id=cart_item_id)
#         if cart_item.quantity > 1:
#             cart_item.quantity -= 1
#             cart_item.save()
#         else:
#             cart_item.delete()
#     except CartItem.DoesNotExist:
#         cart_item = CartItem.objects.create(
#             product = product,
#             quantity = 1,
#             cart = cart,
#         ) 
#         cart_item.save() 
#     return redirect('cart')


def remove_cart_item(request, product_id, cart_item_id):
    product = cart_service.manage_cart_item_service.get_product(product_id)
    if request.user.is_authenticated:
        cart_item = cart_service.manage_cart_item_service.get_cart_item_for_user(
            product=product,
            user=request.user,
            cart_item_id=cart_item_id
        )
    else:
        cart = cart_service.manage_cart_item_service.get_cart(_cart_id(request))

        cart_item = cart_service.manage_cart_item_service.get_cart_item_for_guest(
            product=product,
            cart=cart,
            cart_item_id=cart_item_id
        )

    cart_service.manage_cart_item_service.delete_cart_item(cart_item)
    return redirect('cart')

# def remove_cart_item(request, product_id, cart_item_id):
#     product = get_object_or_404(Product, id=product_id)    
#     if request.user.is_authenticated:
#         cart_item = CartItem.objects.get(product=product, user=request.user, id=cart_item_id)    
#     else:
#         cart = Cart.objects.get(cart_id = _cart_id(request)) # for non loged in users
#         cart_item = CartItem.objects.get(product=product, cart=cart, id=cart_item_id)
#     cart_item.delete()
#     return redirect('cart')



def cart(request):

    try:
        if request.user.is_authenticated:
            cart_items = cart_service.manage_cart_service.get_cart_items(
                user=request.user
            )
        else:
            cart = cart_service.manage_cart_service.get_cart(_cart_id(request))

            cart_items = cart_service.manage_cart_service.get_cart_items(
                cart=cart
            )

        totals = cart_service.manage_cart_service.calculate_cart_totals(cart_items)

    except ObjectDoesNotExist:
        cart_items = []
        totals = {
            "total": 0,
            "quantity": 0,
            "tax": 0,
            "grand_total": 0
        }

    context = {
        'cart_items': cart_items,
        'total': totals['total'],
        'quantity': totals['quantity'],
        'tax': totals['tax'],
        'grand_total': totals['grand_total']
    }
    return render(request, 'store/cart.html', context)

# Create your views here.
# def cart(request):
    
#     try:
#         total = 0
#         qunatity = 0
#         tax = 0
#         grand_total = 0
#         cart_items = []
#         if request.user.is_authenticated:
#             # for loged in users
#             cart_items = CartItem.objects.filter(user=request.user, is_active=True)
#         else:    
#             # for non loged in users
#             cart = Cart.objects.get(cart_id=_cart_id(request))
#             cart_items = CartItem.objects.filter(cart=cart, is_active=True)

#         for cart_item in cart_items:
#             total += (cart_item.product.price * cart_item.quantity)
#             qunatity += cart_item.quantity

#         tax = (total * 2) / 100
#         grand_total = total + tax

#     except ObjectDoesNotExist:
#         pass

#     context = {
#         'total': total,
#         'quantity': qunatity,
#         'cart_items': cart_items,
#         'tax': tax,
#         'grand_total': grand_total
#     }
#     return render(request, 'store/cart.html', context)    


@login_required(login_url='user_login')
def checkout(request):

    try:
        if request.user.is_authenticated:
            cart_items = cart_service.manage_cart_service.get_cart_items(
                user=request.user
            )
        else:
            cart = cart_service.manage_cart_service.get_cart(_cart_id(request))

            cart_items = cart_service.manage_cart_service.get_cart_items(
                cart=cart
            )

        totals = cart_service.manage_cart_service.calculate_cart_totals(cart_items)

    except ObjectDoesNotExist:
        cart_items = []
        totals = {
            "total": 0,
            "quantity": 0,
            "tax": 0,
            "grand_total": 0
        }

    context = {
        'cart_items': cart_items,
        'total': totals['total'],
        'quantity': totals['quantity'],
        'tax': totals['tax'],
        'grand_total': totals['grand_total']
    }
    return render(request, 'store/checkout.html', context)

# @login_required(login_url='user_login')
# def checkout(request):
#     total = 0
#     qunatity = 0
#     tax = 0
#     grand_total = 0
#     cart_items = []

#     try:
#         if request.user.is_authenticated:
#             # for loged in users
#             cart_items = CartItem.objects.filter(user=request.user, is_active=True)
#         else:    
#             # for non loged in users
#             cart = Cart.objects.get(cart_id=_cart_id(request))
#             cart_items = CartItem.objects.filter(cart=cart, is_active=True)

#         for cart_item in cart_items:
#             total += (cart_item.product.price * cart_item.quantity)
#             qunatity += cart_item.quantity

#         tax = (total * 2) / 100
#         grand_total = total + tax

#     except ObjectDoesNotExist:
#         pass

#     context = {
#         'total': total,
#         'quantity': qunatity,
#         'cart_items': cart_items,
#         'tax': tax,
#         'grand_total': grand_total
#     }
#     return render(request, 'store/checkout.html', context)


#  add to the cart againt a single product by id
def add_cart(request, product_id):
    current_user = request.user
    
    # get the current product by id
    product = Product.objects.get(id=product_id)
    
    # if the user is authenticated
    if current_user.is_authenticated:
        # -------------------------------------
        product_variation = []
        if request.method == 'POST': # for post request
            
            for item in request.POST:
                # extract the data from the post request as key value
                key  = item
                value = request.POST[key].strip()
                print(f"The Key is :{key}")
                print(f"The Value is :{value}")
                try:
                    variation = Variation.objects.get(product=product, variation_category__iexact=key, variation_value__iexact=value)
                    product_variation.append(variation)
                except:
                    pass

        is_cart_item_exists = CartItem.objects.filter(product=product, user=current_user).exists()
        # try:
        if is_cart_item_exists:
            cart_item = CartItem.objects.filter(product=product, user=current_user)
            ex_var_list = []
            id = []
            for item in cart_item:
                exting_variation = item.variations.all()
                ex_var_list.append(list(exting_variation))
                id.append(item.id)

            if product_variation in ex_var_list:
                # increase the cart item quantity
                index = ex_var_list.index(product_variation)
                item_id = id[index]
                item = CartItem.objects.get(product=product, id=item_id)
                item.quantity += 1
                item.save()
                # return HttpResponse('true')
            else:
                item = CartItem.objects.create(product=product, quantity=1, user=current_user)
                if len(product_variation) > 0 :
                    item.variations.clear()
                    item.variations.add(*product_variation)
                item.save()
        else:
            print("The variations is not present in the database....")
            cart_item = CartItem.objects.create(
                product = product,
                quantity = 1,
                user = current_user,
            ) 

            if len(product_variation) > 0 :
                cart_item.variations.clear()
                cart_item.variations.add(*product_variation)
            cart_item.save() 
        return redirect('cart')

    else:           # if the user is not authenticated
        product_variation = []
        if request.method == 'POST': # for post request
            
            for item in request.POST:
                # extract the data from the post request as key value
                key  = item
                value = request.POST[key].strip()
                print(f"The Key is :{key}")
                print(f"The Value is :{value}")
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
            cart_item = CartItem.objects.filter(product=product,cart=cart)
            ex_var_list = []
            id = []
            for item in cart_item:
                exting_variation = item.variations.all()
                ex_var_list.append(list(exting_variation))
                id.append(item.id)

            if product_variation in ex_var_list:
                # increase the cart item quantity
                index = ex_var_list.index(product_variation)
                item_id = id[index]
                item = CartItem.objects.get(product=product, id=item_id)
                item.quantity += 1
                item.save()
                # return HttpResponse('true')
            else:
                item = CartItem.objects.create(product=product, quantity=1, cart=cart)
                if len(product_variation) > 0 :
                    item.variations.clear()
                    item.variations.add(*product_variation)
                item.save()
        else:
            print("The variations is not present in the database....")
            cart_item = CartItem.objects.create(
                product = product,
                quantity = 1,
                cart = cart,
            ) 

            if len(product_variation) > 0 :
                cart_item.variations.clear()
                cart_item.variations.add(*product_variation)
            cart_item.save() 
        return redirect('cart')