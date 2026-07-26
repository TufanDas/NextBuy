from category.models import Category
from store.models import Product, Variation
from carts.views import _cart_id,CartItem
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render,redirect,render
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.core.exceptions import ObjectDoesNotExist
from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.user_register, name="user_register"),
    path('user-login/', views.user_login, name="user_login"),
    path('user-logout/', views.user_logout, name="user_logout"),
    path('account_activate/<uidb64>/<token>/', views.account_activation, name="account_activate"),
    path('dashboard/', views.dashboard  , name="dashboard"),
    path('', views.dashboard  , name="dashboard"),
    path('forgot-password/', views.forgot_password, name="forgot_password"),
    path('reset_password_validate/<uidb64>/<token>/', views.reset_password_validate, name="reset_password_validate"),
    path('reset-password/', views.reset_password, name="reset_password"),
    
    path('my-orders/', views.my_orders, name="my_orders"),
    path('edit-profile/', views.edit_profile, name="edit_profile"), 
    path('change-password/', views.change_password, name="change_password"), 
    path('order-detail/<int:order_id>', views.order_detail, name="order_detail"), 
    
    path("contact/", views.contact_view, name="contact"),
]


