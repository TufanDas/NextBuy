from django.contrib import messages

from django.http import HttpResponse
from django.shortcuts import redirect, render,get_object_or_404

from category.models import Category
from .models import Product, ProductGallery
from carts.views import _cart_id,CartItem
from django.core.paginator import EmptyPage, PageNotAnInteger, Paginator
from django.db.models import Q

from .forms import ReviewFormForms
from .models import ReviewRating
from orders.models import OrderProduct
from store import services as store_service

def store(request, category_slug=None):
    page = request.GET.get("page")

    data = store_service.manage_store_service.get_products(category_slug=category_slug,page=page)
    context = {
        'prodducts': data['products'],   # (typo kept as your original)
        'product_count': data['product_count']
    }
    return render(request, 'store/store.html', context)

# # Create your views here.
# def store(request,category_slug=None):
#     categories = None
#     products  = None
 
#     if category_slug != None:
#         categories = get_object_or_404(Category, slug=category_slug)
#         products = Product.objects.filter(category=categories, is_available=True)  

#         paginator = Paginator(products, 6)
#         page = request.GET.get("page")
#         paged_products = paginator.get_page(page)
        
#         product_count = products.count()
#     else:
#         products = Product.objects.all().filter(is_available=True).order_by('id')
#         paginator = Paginator(products, 6)
#         page = request.GET.get("page")
#         paged_products = paginator.get_page(page)
#         product_count = products.count()  

#     context = {
#         'prodducts':paged_products,
#         # 'prodducts':products,
#         'product_count':product_count
#     }
#     return render(request, 'store/store.html',context)

def product_details(request, category_slug, product_slug):
    try:
        cart_id = _cart_id(request)

        context = store_service.manage_product_service.get_full_product_context(
            user=request.user,
            cart_id=cart_id,
            category_slug=category_slug,
            product_slug=product_slug
        )

    except Exception as e:
        raise e

    return render(request, 'store/product_detail.html', context)

# def product_details(request,category_slug, product_slug):
#     try:
#         single_product = Product.objects.get(category__slug=category_slug, slug=product_slug)
#         print(f"Single product is : { single_product} ")

#         in_cart = CartItem.objects.filter(cart__cart_id=_cart_id(request), product=single_product).exists()

#     except Exception as e:
#         raise e
    
#     if request.user.is_authenticated:
#         try:
#             # check  the product id ordered by ususer or not
#             ordered_product  = OrderProduct.objects.filter(user = request.user, product_id = single_product.id).exists()
#         except OrderProduct.DoesNotExist:
#             ordered_product = None
#     else:
#         ordered_product = None
          
#     # get the reviews
#     reviews = ReviewRating.objects.filter(product_id=single_product.id, status=True)
    
#     product_gallery = ProductGallery.objects.filter(product_id=single_product.id)
    
#     context = {
#         'single_product' : single_product,
#         'in_cart':in_cart,
#         'ordered_product':ordered_product,
#         'reviews':reviews,
#         'product_gallery':product_gallery,
#     }

#     return render(request, 'store/product_detail.html', context)



def search(request):
    keyword = request.GET.get('keyword')

    data = store_service.manage_search_service.search_products(keyword)

    print(f"The searched Product: {data['products']}")

    context = {
        'prodducts': data['products'],   # keep same key if template uses it
        'product_count': data['product_count']
    }

    return render(request, 'store/store.html', context)

# def search(request):
#     products = Product.objects.none()  # safe default
#     if 'keyword' in request.GET:
#         keyword = request.GET.get('keyword')
#         if keyword:
#             products = Product.objects.filter(
#                 Q(description__icontains=keyword) |
#                 Q(product_name__icontains=keyword)
#             ).order_by('-created_date')
#             product_count = products.count()
            
#             print(f"The searched Product:{products}")

#     context = {
#         'prodducts': products,
#         'product_count':product_count
#     }
#     return render(request, 'store/store.html', context)

from .forms import ReviewFormForms

def submit_review(request, product_id):
    url = request.META.get('HTTP_REFERER')

    if request.method == 'POST':

        # 🔥 1. Check if review exists (via service)
        existing_review = store_service.manage_review_service.get_review(
            user_id=request.user.id,
            product_id=product_id
        )

        # 🔥 2. Update case
        if existing_review:
            form = ReviewFormForms(request.POST, instance=existing_review)

            if form.is_valid():
                store_service.manage_review_service.update_review(form)

                messages.success(request, "Thank you, your review is updated.")
                return redirect(url)

        # 🔥 3. Create case
        else:
            form = ReviewFormForms(request.POST)

            if form.is_valid():
                store_service.manage_review_service.create_review(
                    user_id=request.user.id,
                    product_id=product_id,
                    cleaned_data=form.cleaned_data,
                    ip=request.META.get('REMOTE_ADDR')
                )

                messages.success(request, "Thank you, your review is submitted.")
                return redirect(url)

        # 🔥 4. Invalid form
        messages.error(request, "Invalid form submission.")
        return redirect(url)


# def contact_us(get):
# def submit_review(request, product_id):
    
#     url = request.META.get('HTTP_REFERER')
    
#     if request.method == 'POST':
#         try:
#             reviews = ReviewRating.objects.get(user__id=request.user.id, product__id=product_id) 
#             form = ReviewFormForms(request.POST, instance=reviews)
#             form.save()
            
#             messages.success(request, "Thank you your review is updated..")
#             return redirect(url)
#         except ReviewRating.DoesNotExist:
#             form = ReviewFormForms(request.POST)
#             if form.is_valid():
#                 data = ReviewRating()
#                 data.subject = form.cleaned_data['subject']
#                 data.rating = form.cleaned_data['rating']
#                 data.review = form.cleaned_data['review']
#                 data.ip = request.META.get('REMOTE_ADDR')
#                 data.product_id = product_id
#                 data.user_id = request.user.id
#                 data.save()
                
#                 messages.success(request, "Thank you your review is updated..")
#                 return redirect(url)
    