from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from carts.models import CartItem
from .forms import OrderForm
from .models import Order, OrderProduct
import datetime
import json
from .models import Payment
from store.models import Product

# order recived email
from django.template.loader import render_to_string
from django.core.mail import EmailMessage

import requests
from orders import services as order_service


# Create your views here.
from orders.services import manage_payment_service
from django.http import JsonResponse
import json


def payments(request):
    body = json.loads(request.body)
    print("-----BODY------>", body) #{'order_id': '2026270663', 'transID': '7W749437J7802912H', 'payment_method': 'PayPal', 'status': 'COMPLETED'}
    
    # 🔥 DB operations via service
    order = order_service.manage_payment_service.get_order(
        user=request.user,
        order_number=body['order_id']
    )

    payment = order_service.manage_payment_service.create_payment(
        user=request.user,
        body=body,
        order=order
    )

    order_service.manage_payment_service.update_order(order, payment)

    order_service.manage_payment_service.move_cart_items_to_order(
        user=request.user,
        order=order,
        payment=payment
    )

    order_service.manage_payment_service.clear_cart(request.user)

    # ✅ NON-DB logic stays in view
    mail_subject = "Thank You for your order!"
    message = render_to_string('orders/order_recived_email.html', {
        'user': request.user,
        'order': order,
    })
    print("__________----------------______________")
    send_email = EmailMessage(mail_subject, message, to=[request.user.email])
    print("send email = ", send_email)
    send_email.send()
    print("----------________________------------------")

    data = {
        'order_number': order.order_number,
        'transID': payment.payment_id,
    }

    return JsonResponse(data)

# def payments(request):
#     body = json.loads(request.body)
#     print(body)
    
#     order = Order.objects.get(user=request.user, is_ordered=False, order_number  = body['orderId'])
#     # store the transatcion details in the payment  model
#     payment = Payment(
#         user = request.user,
#         payment_id = body['transID'],
#         payment_method = body['payment_method'],
#         amount_paid = order.order_total,
#         status = body['status']
#     )
#     payment.save()
#     order.payment = payment
#     order.is_ordered = True
#     order.save()
    
#     # move the cart items to the order product table
#     cart_item = CartItem.objects.filter(user=request.user)
    
#     for item in cart_item:
#         orderproduct = OrderProduct()
#         orderproduct.order = order.id
#         orderproduct.payment = payment
#         orderproduct.user_id = request.user.id
#         orderproduct.product_id = item.product
#         orderproduct.quantity = item.quantity
#         orderproduct.product_price = item.product.price
#         orderproduct.ordered = True
#         orderproduct.save()
        
#         cart_item = CartItem.objects.get(id=item.id)
#         product_variation = CartItem.variations.all()
#         orderproduct = OrderProduct.objects.get(id=orderproduct.id)
#         orderproduct.variations.set(product_variation)
#         orderproduct.save()
        
#         # reduce the quantity uof the sold products
#         product = Product.objects.get(id=item.product_id)
#         product.stock -= item.quantity
#         product.save()
        
#     # clear the cart
#     CartItem.objects.filter(user=request.user).delete()
    
#     #  Send order recived email to customer
#     mail_subject = "Thank You for your order!"
#     massege = render_to_string('orders/order_recived_email.html', {
#         'user':request.user,
#         'order': order,
#     })
#     to_email = request.user.email
#     send_email = EmailMessage(mail_subject, massege, to=[to_email])
#     send_email.send()
    
#     # send order number and transaction id back to sendData method via json response
#     data = {
#         'order_number': order.order_number, 
#         'transID':payment.payment_id,
#     }
#     return JsonResponse(data)
#     return render(request, 'orders/payments.html')

# # order creation
def place_order(request):
    current_user = request.user
    # 🔥 get cart items
    cart_items = order_service.manage_order_service.get_cart_items(current_user)
    cart_count = cart_items.count()

    if cart_count <= 0:
        return redirect('store')

    # 🔥 calculate totals
    totals = order_service.manage_order_service.calculate_totals(cart_items)

    if request.method == 'POST':
        form = OrderForm(request.POST)

        if form.is_valid():

            # 🔥 create order
            order = order_service.manage_order_service.create_order(
                user=current_user,
                cleaned_data=form.cleaned_data,
                totals=totals,
                ip=request.META.get('REMOTE_ADDR')
            )

            # 🔥 generate order number
            order = order_service.manage_order_service.generate_order_number(order)

            context = {
                'order': order,
                'cart_items': cart_items,
                'total': totals['total'],
                'tax': totals['tax'],
                'grand_total': totals['grand_total']
            }

            return render(request, 'orders/payments.html', context)

    return redirect('checkout')

# # order creation
# def place_order(request, total=0, grand_total=0):
#     current_user = request.user    
    
#     # if the cart count is less than or equal to the zero then redirect to shop
#     cart_items = CartItem.objects.filter(user=current_user)
#     cart_count = cart_items.count()
    
#     if cart_count <= 0:
#         return redirect('store')
    
#     grand_total = 0
#     tax = 0
#     quantity=0
    
#     for cart_item in cart_items:
#         total += (cart_item.product.price * cart_item.quantity)
#         quantity += cart_item.quantity
#     tax = (3 * total)/100
#     grand_total = total + tax
    
#     if request.method == 'POST':
#         form = OrderForm(request.POST)        
#         if form.is_valid():
#             # store all the billing information inside the order table
#             data = Order()
#             data.user = current_user
#             data.first_name =  form.cleaned_data['first_name']
#             data.last_name =  form.cleaned_data['last_name']
#             data.phone =  form.cleaned_data['phone']
#             data.email =  form.cleaned_data['email']
#             data.addres_line_1 =  form.cleaned_data['addres_line_1']
#             data.addres_line_2 =  form.cleaned_data['addres_line_2']
#             data.city =  form.cleaned_data['city']
#             data.state =  form.cleaned_data['state']
#             data.country =  form.cleaned_data['country']
#             data.order_note =  form.cleaned_data['order_note']
#             data.order_total =  grand_total
#             data.tax =  tax
#             data.ip = request.META.get('REMOTE_ADDR')            
#             data.save()
            
#             # generate order number
#             yr = int(datetime.date.today().strftime('%Y'))
#             dt = int(datetime.date.today().strftime('%d'))
#             mt = int(datetime.date.today().strftime('%m'))
#             print("--->",mt)
#             d = datetime.date(yr,mt,dt)
#             current_date = d.strftime("%Y%d%m")  #20020322
            
#             order_number  = current_date+str(data.id) #20020322 + 1 -> unique order_number
#             data.order_number = order_number
#             data.save()
            
#             order = Order.objects.get(user=current_user, is_ordered=False, order_number = order_number)
#             context = {
#                 'order': order, 
#                 'cart_items':cart_items,
#                 'total':total,
#                 'tax':tax,
#                 'grand_total':grand_total
#             }
#             return render(request, 'orders/payments.html', context)
#     else:
#         return redirect('checkout')
#     # return HttpResponse('ok')
    

def order_complete(request):
    order_number = request.GET.get('order_number')
    transID = request.GET.get('payment_id')

    try:
        order = order_service.manage_order_complete_service.get_order(order_number)
        ordered_products = order_service.manage_order_complete_service.get_ordered_products(order)
        payment = order_service.manage_order_complete_service.get_payment(transID)
        subtotal = order_service.manage_order_complete_service.calculate_subtotal(ordered_products)

        context = {
            'order': order,
            'ordered_products': ordered_products,
            'order_number': order.order_number,
            'transID': payment.payment_id,
            'payment': payment,
            'subtotal': subtotal
        }

        return render(request, 'orders/order_complete.html', context)

    except Exception:
        return redirect('home')

# def order_complete(request):
#     order_number = request.GET.get('order_number')
#     transID = request.GET.get('payment_id')

#     try:
#         order = Order.objects.get(order_number=order_number, is_ordered=True)
#         ordered_products = OrderProduct.objects.filter(order_id=order.id)
        
#         subtotal = 0
#         for i in ordered_products:
#             subtotal += i.product_price * i.quantity
            
#         payment = Payment.objects.get(payment_id=transID)

#         context = {
#             'order': order,
#             'ordered_products': ordered_products,
#             'order_number': order.order_number,
#             'transID' : payment.payment_id,
#             'payment' : payment,
#             'subtotal': subtotal
#         }
#         return render(request, 'orders/order_complete.html', context)
#     except (Payment.DoesNotExist, Order.DoesNotExist):
#         return redirect('home')