from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('api/', include('book_api.urls')),
    path('secure-login/', admin.site.urls),
    # fake admin honeypot
    path('admin/', include('admin_honeypot.urls', namespace='admin_honeypot')), # store the ip address and number of time someone tries to loged in
    path('', views.home, name='home'),
    path('store/', include('store.urls')),
    path('account/', include('accounts.urls')),
    path('cart/', include('carts.urls')),
    path('orm/', include('ORM.urls')),
    path('student/', include('student.urls')),
    path('orders/', include('orders.urls')),
    
    # OAUTH path
    path('oauth/', include('allauth.urls'))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


"""

Django Ecommerce Advanced Project - 96 Edit Profile Functionality
https://www.youtube.com/watch?v=Wfjgd-1Z6fA&list=PLFNQLcwO1GaZIcsC9aG50ipBWwceehw1d&index=2

timestamp: 07:16:17
"""