from django.shortcuts import render

from django.http import JsonResponse

from django.template.loader import render_to_string

from django.views import View

from ..manage_ordered_product_form import (OrderProductForm)

from ..services.manage_order_product_service import (
    OrderProductService
)


from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManageOrderProductView(View):

    template_name = (
        'manage_order_product/manage_order_product.html'
    )

    def get(self, request):

        order_products = (
            OrderProductService.get_all_order_products()
        )

        form = OrderProductForm()

        context = {

            'order_products': order_products,
            'form': form

        }

        return render(
            request,
            self.template_name,
            context
        )

    def post(self, request):

        order_product_id = request.POST.get(
            'order_product_main_id'
        )

        if order_product_id:

            return self.update_order_product(
                request,
                order_product_id
            )

        return self.create_order_product(request)

    def create_order_product(self, request):

        form = OrderProductForm(
            request.POST
        )

        if form.is_valid():

            order_product = (
                OrderProductService.create_order_product(
                    form
                )
            )

            row_html = render_to_string(

                'manage_order_product/order_product_row.html',

                {

                    'order_product': order_product

                }

            )

            return JsonResponse({

                'status': 'success',
                'message': 'Order Product created successfully',
                'row_html': row_html

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })

    def update_order_product(
            self,
            request,
            order_product_id
    ):

        order_product = (
            OrderProductService.get_order_product_by_id(
                order_product_id
            )
        )

        form = OrderProductForm(

            request.POST,
            instance=order_product

        )

        if form.is_valid():

            updated_order_product = (
                OrderProductService.update_order_product(
                    form
                )
            )

            row_html = render_to_string(

                'manage_order_product/order_product_row.html',

                {

                    'order_product': updated_order_product

                }

            )

            return JsonResponse({

                'status': 'success',

                'message':
                    'Order Product updated successfully',

                'row_html': row_html,

                'order_product_id':
                    updated_order_product.id

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeleteOrderProductView(View):

    def post(self, request, order_product_id):

        order_product = (
            OrderProductService.get_order_product_by_id(
                order_product_id
            )
        )

        OrderProductService.delete_order_product(
            order_product
        )

        return JsonResponse({

            'status': 'success',
            'message':
                'Order Product deleted successfully'

        })