from django.urls import path
from .category import views 
from .category.views import manage_category_views

from .product.views.manage_product_views import ProductView, ProductDeleteView
from .views import ManageAdminView

from .users.views.manage_user_views import ManageUserView, DeleteUserView

from .product_variations.views.manage_variation_views import ManageVariationView, DeleteVariationView

from .review_rating.views.manage_review_views import ManageReviewView, DeleteReviewView

from .product_gallery.views.manage_gallery_views import ManageGalleryView, DeleteGalleryView

from .cart_Item.views.manage_cart_item_views import ManageCartItemView, DeleteCartItemView

from .payments.views.manage_payment_views import ManagePaymentView, DeletePaymentView

from .orders.views.manage_order_views import ManageOrderView, DeleteOrderView

from .ordered_product.views.manage_order_product_views import ManageOrderProductView, DeleteOrderProductView

urlpatterns = [
    path('', ManageAdminView.as_view(), name='manage_admin_home'),

    path('category/', manage_category_views.CategoryPageView.as_view(), name='category_page'),
    path('category/create/', manage_category_views.CategoryCreateView.as_view(), name='create_category'),
    path('category/update/<int:pk>/', manage_category_views.CategoryUpdateView.as_view(), name='update_category'),
    path('category/category/delete/<int:pk>/', manage_category_views.CategoryDeleteView.as_view(), name='delete_category'),

    path('products/', ProductView.as_view(), name='product_crud'),
    path('products/delete/<int:product_id>/', ProductDeleteView.as_view(), name='delete_product'),

    path('users/', ManageUserView.as_view(),name='manage_users'),
    path('users/delete/<int:user_id>/', DeleteUserView.as_view(), name='delete_user'),

    path('variations/', ManageVariationView.as_view(), name='manage_variations'),
    path('variations/delete/<int:variation_id>/', DeleteVariationView.as_view(), name='delete_variation'),

    path('reviews/', ManageReviewView.as_view(), name='manage_reviews'),
    path('reviews/delete/<int:review_id>/', DeleteReviewView.as_view(), name='delete_review'),

    path('gallery/', ManageGalleryView.as_view(), name='manage_gallery'),
    path('gallery/delete/<int:gallery_id>/', DeleteGalleryView.as_view(), name='delete_gallery'),

    path('cart-items/', ManageCartItemView.as_view(), name='manage_cart_items'),
    path('cart-items/delete/<int:cart_item_id>/', DeleteCartItemView.as_view(), name='delete_cart_item'),

    path('payments/', ManagePaymentView.as_view(), name='manage_payments'),
    path('payments/delete/<int:payment_id>/', DeletePaymentView.as_view(), name='delete_payment'),

    path('orders/', ManageOrderView.as_view(), name='manage_orders'),
    path('orders/delete/<int:order_id>/', DeleteOrderView.as_view(), name='delete_order'),

    path('order-products/', ManageOrderProductView.as_view(), name='manage_order_products'),
    path('order-products/delete/<int:order_product_id>/', DeleteOrderProductView.as_view(), name='delete_order_product'),
]
