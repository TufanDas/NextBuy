from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf.urls.static import static
from django.conf import settings
from accounts import views as acc_view

urlpatterns = [
    path('admin/', include('super_admin.urls')),
    path('api/', include('book_api.urls')),
    path('secure-login/', admin.site.urls),
    # fake admin honeypot
    path('admin/', include('admin_honeypot.urls', namespace='admin_honeypot')), # store the ip address and number of time someone tries to loged in
    path('', views.home, name='home'),
    path('store/', include('store.urls')),
    path('account/', include('accounts.urls')),
    path('cart/', include('carts.urls')),
    path('orm/', include('ORM.urls')),
    path('orders/', include('orders.urls')),
    path('user-login/', acc_view.user_login, name="user_login"),
    
    # OAUTH path
    path('oauth/', include('allauth.urls'))
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


# Django Ecommerce Advanced Project - 74 PayPal Payment Gateway Integration
# pament is successfull and need the payments table insert the data