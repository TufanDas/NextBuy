from django.urls import path
from .category import views 
from .category.views import manage_category_views

urlpatterns = [
    path('', manage_category_views.CategoryPageView.as_view(), name='category_page'),
    path('create/', manage_category_views.CategoryCreateView.as_view(), name='create_category'),
    path('update/<int:pk>/', manage_category_views.CategoryUpdateView.as_view(), name='update_category'),
    path('delete/<int:pk>/', manage_category_views.CategoryDeleteView.as_view(), name='delete_category'),
]