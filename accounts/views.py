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

# varification email
from django.contrib.auth.decorators import login_required
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import EmailMessage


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
        print(f"Email :{email}")
        print(f"password :{password}")

        user = auth.authenticate(email=email, password=password)
        if user is not None:
            auth.login(request,user)
            messages.success(request, 'You are logen in.')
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
    # return render(request, 'accounts/user_logout.html')


def account_activation(request, uidb64, token):
    try:
        uid = urlsafe_base64_decode(uidb64).decode()
        user = Account._default_manager.get(pk=uid)
    except(TypeError, ValueError, OverflowError, Account.DoesNotExist):
        user = None
    if user is not None and default_token_generator.chack_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, 'Congratulations! Your Account is activated.')
    else:
        messages.error(request, 'Invalid activation link')
        return redirect('user_register')
    return HttpResponse("ok") 

@login_required(login_url='user_login')
def dashboard(request):
    return render(request,'accounts/dashboard.html')
    return HttpResponse('dashboard ok')