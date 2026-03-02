from django.urls import path
from . import views

urlpatterns = [
    path('place-order', views.place_order, name = "place_order"),
    path('payments', views.payments, name = "payments"),
    
# Django Ecommerce Advanced Project - 77 Set Variations to Order Product
]

