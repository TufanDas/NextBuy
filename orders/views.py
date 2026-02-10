from django.shortcuts import render, redirect
from django.http import HttpResponse
from carts.models import CartItem
from .forms import OrderForm
from .models import Order, OrderProduct
import datetime

# Create your views here.
def place_order(request, total=0, grand_total=0):
    current_user = request.user    
    
    # if the cart count is less than or equal to the zero then redirect to shop
    cart_item = CartItem.objects.filter(user=current_user)
    cart_count = cart_item.count()
    
    if cart_count <= 0:
        return redirect('store')
    
    grand_total = 0
    tax = 0
    quantity=0
    
    for cart_item in cart_item:
        total += (cart_item.product.price * cart_item.quantity)
        quantity += cart_item.quantity
    tax = (3 * total)/100
    grand_total = total + tax
    
    if request.method == 'POST':
        form = OrderForm(request.POST)        
        if form.is_valid():
            # store all the billing information inside the order table
            data = Order()
            data.user = current_user
            data.first_name =  form.cleaned_data['first_name']
            data.last_name =  form.cleaned_data['last_name']
            data.phone =  form.cleaned_data['phone']
            data.email =  form.cleaned_data['email']
            data.addres_line_1 =  form.cleaned_data['addres_line_1']
            data.addres_line_2 =  form.cleaned_data['addres_line_2']
            data.city =  form.cleaned_data['city']
            data.state =  form.cleaned_data['state']
            data.country =  form.cleaned_data['country']
            data.order_note =  form.cleaned_data['order_note']
            data.order_total =  grand_total
            data.tax =  tax
            data.ip = request.META.get('REMOTE_ADDR')            
            data.save()
            
            # generate order number
            yr = int(datetime.date.today().strftime('%Y'))
            dt = int(datetime.date.today().strftime('%d'))
            mt = int(datetime.date.today().strftime('%m'))
            d = datetime.date(yr,dt,mt)
            current_date = d.strftime("%Y%d%m")  #20020322
            
            order_number  = current_date+str(data.id) #20020322 + 1 -> unique order_number
            data.order_number = order_number
            data.save()
            return redirect('checkout')
        else:
            return redirect('checkout')
    return redirect('checkout')
    # return HttpResponse('ok')