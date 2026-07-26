from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View
from ..manage_cart_item_form import CartItemForm
from ..services.manage_cart_item_service import (CartItemService)
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManageCartItemView(View):
    
    template_name = 'manage_cart_item/manage_cart_item.html'
    
    def get(self, request):
        cart_items = CartItemService.get_all_cart_items()
        form = CartItemForm()
        context = {
            'cart_items': cart_items,
            'form': form
        }
        return render(request,self.template_name,context)

    def post(self, request):
        cart_item_id = request.POST.get('cart_item_id')
        if cart_item_id:
            return self.update_cart_item(request,cart_item_id)
        return self.create_cart_item(request)

    def create_cart_item(self, request):

        form = CartItemForm(request.POST)
        if form.is_valid():
            cart_item = CartItemService.create_cart_item(form)
            row_html = render_to_string(
                'manage_cart_item/cart_item_row.html',
                {'cart_item': cart_item}
            )

            return JsonResponse({
                'status': 'success',
                'message': 'Cart item created successfully',
                'row_html': row_html
            })
        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })

    def update_cart_item(self, request, cart_item_id):
        cart_item = CartItemService.get_cart_item_by_id(cart_item_id)
        form = CartItemForm(request.POST,instance=cart_item)
        if form.is_valid():
            updated_cart_item = CartItemService.update_cart_item(form)
            row_html = render_to_string('manage_cart_item/cart_item_row.html',{'cart_item': updated_cart_item})
            return JsonResponse({
                'status': 'success',
                'message': 'Cart item updated successfully',
                'row_html': row_html,
                'cart_item_id': updated_cart_item.id
            })
        return JsonResponse({
            'status': 'error',
            'errors': form.errors
        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeleteCartItemView(View):
    def post(self, request, cart_item_id):
        cart_item = CartItemService.get_cart_item_by_id(cart_item_id)
        CartItemService.delete_cart_item(cart_item)
        return JsonResponse({
            'status': 'success',
            'message': 'Cart item deleted successfully'
        })