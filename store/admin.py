from django.contrib import admin
from .models import Product, Variation, ReviewRating

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'product_name', 'slug', 'price', 'stock', 'category', 'modified_date', 'images', 'is_available')
    prepopulated_fields = {'slug':('product_name',)}

class VariationAdmin(admin.ModelAdmin):
    list_display = ('product', 'variation_category', 'variation_value', 'is_active')
    list_editable = ('is_active',)
    list_filter = ('product', 'variation_category', 'variation_value')

# class ReviewRatingAdmin(admin.ModelAdmin):
#     list_display = 
#     list_editable = 
#     list_filter = 
#     pass

# admin.site.register(Product)
admin.site.register(Product, ProductAdmin)
admin.site.register(Variation, VariationAdmin)
admin.site.register(ReviewRating)