from django.http import HttpResponse
from django.shortcuts import render
from store.models import Product, ReviewRating

def home(request):
    products = Product.objects.all().filter(is_available=True).order_by('created_date')

    # products = Product.objects.all().filter(is_available=True).order_by('created_date')[:8]

    for single_product in products:
        # get the reviews
        reviews = ReviewRating.objects.filter(product_id=single_product.id, status=True)
        
    context = {
        'prodducts':products,
        'reviews':reviews,
    }
    return render(request, 'NextBuy/home.html', context)