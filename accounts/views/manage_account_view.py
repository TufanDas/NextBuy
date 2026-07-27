from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import auth
from category.models import Category
from carts.views import _cart_id,CartItem
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db.models import Q
from ..forms import RegistrationForm, UserForm, UserProfileForm
from ..models import Account, UserProfile
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from carts.models import Cart,CartItem
from carts.views import _cart_id # function to get the cart id from the session

# varification email
from django.contrib.auth.decorators import login_required
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import EmailMessage

import requests

from orders.models import Order, OrderProduct
from accounts import services as account_service
from carts import services as cart_service
import utils
from orders import services as order_service

def user_register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            phone_number = form.cleaned_data['phone_number']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            username = email.split("@")[0]

            # user = Account.objects.create_user(first_name=first_name, last_name=last_name, email=email, username=username,  password=password)
            user = account_service.manage_account_service.create_account(first_name,last_name,email,username,password)
            user.phone_number = phone_number
            user.save()
            
            # create user profile
            profile = UserProfile()
            profile.user_id = user.id
            profile.profile_picture = 'default/default-user.png'
            profile.save()

            # user activation through email varifaication
            current_site = get_current_site(request)
            mail_subject = "Please activate your account"
            massege = render_to_string('accounts/account_varification_email.html', {
                'user':user,
                'domain':current_site,
                'uid':urlsafe_base64_encode(force_bytes(user.pk)),
                'token':default_token_generator.make_token(user),
            })
            to_email = email
            send_email = EmailMessage(mail_subject, massege, to=[to_email])
            send_email.send()
            messages.success(request, 'Thank you for registering us. we have sent you a varification email to your email address, please verify it.')

            return redirect('/account/user-login/?command=verification&email='+email)
            # return redirect('/user-login/?command=verification&email='+email)
    else:
        form = RegistrationForm()
    context = {
        'form':form
    }
    return render(request,'accounts/user_register.html', context)
    
def user_login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        print(f"Login Email :{email}")
        print(f"Login password :{password}")

        user = auth.authenticate(email=email, password=password)
        if user is not None:
            try:
                cart_id = utils.manage_get_session_key._get_cart_id(request)
                # get the cart object
                cart = cart_service.manage_cart_service.get_cart(cart_id)
                is_cart_item_exists = cart_service.manage_cart_item_service.cart_item_exists_or_not(cart)
                # is_cart_item_exists = CartItem.objects.filter(cart=cart).exists()
                if is_cart_item_exists:
                    cart_item = cart_service.manage_cart_item_service.get_cart_item(cart)
                    print("Cart item is : " , cart_item)
                    
                    # getting the product variation by cart id
                    product_variation = []
                    for item in cart_item:
                       varistion = item.variations.all() 
                       product_variation.append(list(varistion)) # convert the queryset to list and append to the product_variation list
                       
                    # getting the cart item from the user to access his product variation
                    cart_item = cart_service.manage_cart_item_service.get_cart_item_by_user(user=user)
                    
                    ex_var_list = []
                    id = []
                    
                    for item in cart_item:
                        exting_variation = item.variations.all() 
                        ex_var_list.append(list(exting_variation))
                        id.append(item.id)
                    
                    for pr in product_variation:
                        if pr in ex_var_list:
                            index = ex_var_list.index(pr)
                            item_id = id[index]
                            # item = CartItem.objects.get(id=item_id)
                            item = cart_service.manage_cart_item_service.get_cart_item_by_id(item_id)
                            item.quantity += 1
                            item.user = user
                            item.save()
                        else:
                            cart_item = cart_service.manage_cart_item_service.get_cart_item(cart)
                            for item in cart_item:
                                item.user = user
                                item.save()
            except:
                pass
            auth.login(request,user)
            messages.success(request, 'You are logen in.')
            url = request.META.get('HTTP_REFERER')
            try:
                query = requests.utils.urlparse(url).query
                # print('query ->', query) 
                # print('------')
                # next=/cart/checkout/
                params = dict(x.split("=") for x in query.split('&'))
                if 'next' in params:
                    nextPage = params['next']
                    return redirect(nextPage)
                # print('params -> ', params) # params ->  {'next': '/cart/checkout/'}
                # print('------')
            except:
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid login credentials..')
            return redirect('user_login')
    return render(request, 'accounts/user_login.html')


@login_required(login_url='user_login')
def user_logout(request):
    auth.logout(request)
    messages.success(request, 'You are logged out.')
    return redirect('user_login')


def account_activation(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = Account._default_manager.get(pk=uid)
    except(TypeError, ValueError, OverflowError, Account.DoesNotExist):
        user = None
    if user is not None and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, 'Congratulations! Your Account is activated.')
    else:
        messages.error(request, 'Invalid activation link')
        return redirect('user_register')
    return redirect('user_login')
    

# @login_required(login_url='user_login')
# def dashboard(request):
#     orders = Order.objects.order_by('created_at').filter(user_id=request.user, is_ordered=True)
#     orders_count = orders.count()
#     userprofile = UserProfile.objects.get(user_id=request.user.id)
#     print("user profile = >>> :", userprofile.profile_picture)
#     print("user profile = >>> :", userprofile.profile_picture.url)
#     context ={
#         'order_count':orders_count,
#         'userprofile':userprofile,
#     }
#     return render(request,'accounts/dashboard.html', context)


@login_required(login_url='user_login')
def dashboard(request):
    # gettig the order_count and user_profile data
    context = account_service.manage_dashboard_service.get_dashboard_data(request.user)
    return render(request,'accounts/dashboard.html', context)


def forgot_password(request):
    if request.method == 'POST':
        email = request.POST['email']
        account_exists = account_service.manage_account_service.account_exists_or_not(email)
        if account_exists:
            # get user by email
            user = account_service.manage_account_service.get_user_by_email(email)
            # user = Account.objects.get(email__exact=email) # case sensitive exact 
            print("Account has the exists..")

            # reset password
            current_site = get_current_site(request) #returns the current website/domain info based on the request.
            mail_subject = "Reset Your Password."
            massege = render_to_string('accounts/reset_password_email.html', {
                'user':user,
                'domain':current_site,
                'uid':urlsafe_base64_encode(force_bytes(user.pk)),
                'token':default_token_generator.make_token(user),
            })
            to_email = email
            send_email = EmailMessage(mail_subject, massege, to=[to_email])
            send_email.send()

            messages.success(request, 'password reset email has been sent to your email address.')
            return redirect('user_login')
        else:
            messages.error(request, 'Account Does not exists.')
            return redirect('forgot_password')
    return render(request, 'accounts/forget_password.html')


def reset_password_validate(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        
        # get the user by id
        user = Account._default_manager.get(pk=uid) # Works even if manager is customized
    
    except(TypeError, ValueError, OverflowError, Account.DoesNotExist):
        user = None
    
    if user is not None and default_token_generator.check_token(user, token):
        request.session['uid'] = uid
        messages.success(request, 'please reset your password..')
        return redirect('reset_password')
    else:
        messages.error(request, 'this link is expired!')
        return redirect('user_login')
    
def reset_password(request):
    if request.method == 'POST':
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password == confirm_password:
            uid = request.session.get('uid')
            # user = Account.objects.get(pk=uid)
            user = account_service.manage_account_service.get_user_by_id(uid)
            user.set_password(password) # this function is hashed the password
            print(f"Checkd The user password is : {user.set_password(password)}")
            user.save()
            messages.success(request, 'password reset is successfull.')
            return redirect('user_login')
        else:
            messages.error(request, 'Passwords does not matched')
            return redirect('reset_password')
    else:
        return render(request, 'accounts/reset_password.html')
    
    
def my_orders(request):
    print("My orders is called....")
    orders = order_service.manage_order_service.get_user_orders(request.user)
    print("orders = ", orders)
    context = {
        'orders':orders
    }
    return render(request, 'accounts/my_orders.html', context)


@login_required(login_url='user_login')
def edit_profile(request):
    userprofile = get_object_or_404(UserProfile, user=request.user)
    if request.method == 'POST':
        user_form = UserForm(request.POST, instance=request.user) # update the profile
        profile_form = UserProfileForm(request.POST, request.FILES, instance=userprofile)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'your profile has been updated.')
            return redirect('edit_profile')
    else:
        user_form = UserForm(instance=request.user)
        profile_form = UserProfileForm(instance=userprofile)
    
    context = {
        'user_form':user_form,
        'profile_form':profile_form,
        'userprofile':userprofile
    }
    return render(request, 'accounts/edit_profile.html', context)


@login_required(login_url='user_login')
def change_password(request):
    if request.method == 'POST':
        
        current_password = request.POST['current_password']
        new_password = request.POST['new_password']
        confirm_password = request.POST['confirm_password']
        
        # get user by username
        user = account_service.manage_account_service.get_user_by_username(request.user.username)
        if new_password == confirm_password:
            success = user.check_password(current_password)
            if success:
                user.set_password(new_password) # built in function including hashing
                user.save()
                # auth.logout(request) # other thing logout user after chenging the password
                messages.success(request, "password updatesd successfully")
                return redirect('change_password')
            else:
                messages.error(request, 'please enter a valid current password')
                return redirect('change_password')
        else:
            messages.error(request, "Password does not matched.")
            return redirect('change_password')
        
    context = {
        
    }
    return render(request, 'accounts/change_password.html', context)



@login_required(login_url='user_login')
def order_detail(request, order_id):

    # get orderProduct details by order_id
    order_detail = order_service.manage_order_service.get_order_by_order_id(order_id)
    # order_detail = OrderProduct.objects.filter(order__order_number=order_id)
    
    # get order by order_id
    order = order_service.manage_order_service.get_order_by_id(order_id)
    # order = Order.objects.get(order_number=order_id)
    print(f"Order Details = {order_detail}")
    print(f"Order = {order}")
    subtotal = 0
    
    for i in order_detail:
        subtotal += i.product_price * i.quantity

    context = {
        'order_detail':order_detail,
        'order':order,    
        'subtotal':subtotal,    
    }
    return render(request, 'accounts/order_detail.html', context)


def oauth(request):
    return render(request, 'oauth/social_login.html')