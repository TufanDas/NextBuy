from django.contrib import admin
from .models import Order, OrderProduct, Payment

class OrderProductInLine(admin.TabularInline):
    model = OrderProduct
    readonly_fields = ('payment', 'user', 'product', 'quantity', 'product_price', 'ordered')
    extra = 0
    

class OrderAdmin(admin.ModelAdmin):
    list_display = [field.name for field in Order._meta.fields]
    # list_display = ['first_name', 'last_name', 'phone', 'email', 'addres_line_1', 'addres_line_2', 'country', 'state', 'city', 'order_note']
    list_display = ['order_number', 'full_name', 'phone', 'email', 'city', 'order_total', 'tax', 'status', 'is_ordered', 'created_at']
    list_filter = ['status', 'is_ordered']
    search_fields = ['order_number', 'first_name', 'last_name', 'phone', 'email']
    list_per_page = 20
    
    inlines = [OrderProductInLine]
    
    
# Register your models here.
class PaymentAdmin(admin.ModelAdmin):
    # list_display = ('id', 'product_name', 'slug', 'price', 'stock', 'category', 'modified_date', 'images', 'is_available')
    # prepopulated_fields = {'slug':('product_name',)}
    pass


class OrderProductAdmin(admin.ModelAdmin):
    # list_display = ('product', 'variation_category', 'variation_value', 'is_active')
    # list_editable = ('is_active',)
    # list_filter = ('product', 'variation_category', 'variation_value')
    pass

# admin.site.register(Product)
admin.site.register(Order, OrderAdmin)
admin.site.register(Payment, PaymentAdmin)
admin.site.register(OrderProduct, OrderProductAdmin)