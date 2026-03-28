from django.contrib import admin
from django.urls import path, include
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('api/', include('book_api.urls')),
    path('admin/', admin.site.urls),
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
https://www.youtube.com/watch?v=PLLhxMLu_Wo&list=PLFNQLcwO1GaZg65xZ1PrlOY5mP4bnedaT&index=103
"""