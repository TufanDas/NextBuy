from django.shortcuts import render

from django.http import JsonResponse

from django.template.loader import render_to_string

from django.views import View

from ..manage_order_form import OrderForm

from ..services.manage_order_service import (
    OrderService
)

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManageOrderView(View):

    template_name = 'manage_order/manage_order.html'

    def get(self, request):

        orders = OrderService.get_all_orders()

        form = OrderForm()

        context = {

            'orders': orders,
            'form': form

        }

        return render(
            request,
            self.template_name,
            context
        )

    def post(self, request):

        order_id = request.POST.get(
            'order_main_id'
        )

        if order_id:

            return self.update_order(
                request,
                order_id
            )

        return self.create_order(request)

    def create_order(self, request):

        form = OrderForm(
            request.POST
        )

        if form.is_valid():

            order = OrderService.create_order(
                form
            )

            row_html = render_to_string(

                'manage_order/order_row.html',

                {'order': order}

            )

            return JsonResponse({

                'status': 'success',
                'message': 'Order created successfully',
                'row_html': row_html

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })

    def update_order(self, request, order_id):

        order = OrderService.get_order_by_id(
            order_id
        )

        form = OrderForm(
            request.POST,
            instance=order
        )

        if form.is_valid():

            updated_order = OrderService.update_order(
                form
            )

            row_html = render_to_string(

                'manage_order/order_row.html',

                {'order': updated_order}

            )

            return JsonResponse({

                'status': 'success',
                'message': 'Order updated successfully',
                'row_html': row_html,
                'order_id': updated_order.id

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeleteOrderView(View):

    def post(self, request, order_id):

        order = OrderService.get_order_by_id(
            order_id
        )

        OrderService.delete_order(order)

        return JsonResponse({

            'status': 'success',
            'message': 'Order deleted successfully'

        })