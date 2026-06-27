from django.shortcuts import render
from django.core.cache import cache
from store.models import Product, ReviewRating
from django.http import HttpResponse

def home(request):
    products = cache.get('home_products')
    reviews = cache.get('home_reviews')

    if products is None or reviews is None:
        print("DB HIT 🔥")

        # products = Product.objects.all().filter(is_available=True).order_by('created_date')
        products = Product.objects.all().filter(is_available=True).order_by('?') # random order

        for single_product in products:
            # get the reviews
            reviews = ReviewRating.objects.filter(product_id=single_product.id,status=True)
            print("------>>>> "," : ", reviews)

        cache.set('home_products', products, timeout=60 * 2)#(2 minutes)
        cache.set('home_reviews', reviews, timeout=60 * 2)#(2 minutes)

    context = {
        'prodducts': products,
        'reviews': reviews,
    }

    return render(request, 'NextBuy/home.html', context)