from django.http import HttpResponse
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import auth
from category.models import Category
from carts.views import _cart_id,CartItem
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db.models import Q
from .forms import RegistrationForm
from .models import Account
from django.contrib import messages
from django.contrib.auth.decorators import login_required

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
            user = Account.objects.create_user(first_name=first_name, last_name=last_name, email=email, username=username,  password=password)
            user.phone_number = phone_number
            user.save()
            messages.success(request, 'Registration Successfull.')
            return redirect('user_register')
    else:
        form = RegistrationForm()
    context = {
        'form':form
    }
    return render(request,'accounts/user_register.html', context)

def user_login(request):
    if request.method == 'POST':
        print("The post request is:",request.method)
        email = request.POST['email']
        password = request.POST['password']
        print(f"Email :{email}")
        print(f"password :{password}")

        user = auth.authenticate(email=email, password=password)
        if user is not None:
            auth.login(request,user)
            messages.success(request, 'You are logen in.')
            return redirect('home')
        else:
            messages.error(request, 'Invalid login credentials..')
            return redirect('user_login')
    return render(request, 'accounts/user_login.html')

@login_required(login_url='user_login')
def user_logout(request):
    auth.logout(request)
    messages.success(request, 'You are logged out.')
    return redirect('user_login')
    # return render(request, 'accounts/user_logout.html')