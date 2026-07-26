from django.shortcuts import render
from django.http import JsonResponse
from django.template.loader import render_to_string
from django.views import View

from ..manage_payment_form import PaymentForm

from ..services.manage_payment_service import (
    PaymentService
)

from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from decorators.permission_decorator import admin_required


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class ManagePaymentView(View):

    template_name = 'manage_payment/manage_payment.html'

    def get(self, request):

        payments = PaymentService.get_all_payments()

        form = PaymentForm()

        context = {

            'payments': payments,
            'form': form

        }

        return render(
            request,
            self.template_name,
            context
        )

    def post(self, request):

        payment_id = request.POST.get(
            'payment_main_id'
        )

        if payment_id:

            return self.update_payment(
                request,
                payment_id
            )

        return self.create_payment(request)

    def create_payment(self, request):

        form = PaymentForm(
            request.POST
        )

        if form.is_valid():

            payment = PaymentService.create_payment(
                form
            )

            row_html = render_to_string(
                'manage_payment/payment_row.html',
                {'payment': payment}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'Payment created successfully',
                'row_html': row_html

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })

    def update_payment(self, request, payment_id):

        payment = PaymentService.get_payment_by_id(
            payment_id
        )

        form = PaymentForm(
            request.POST,
            instance=payment
        )

        if form.is_valid():

            updated_payment = PaymentService.update_payment(
                form
            )

            row_html = render_to_string(
                'manage_payment/payment_row.html',
                {'payment': updated_payment}
            )

            return JsonResponse({

                'status': 'success',
                'message': 'Payment updated successfully',
                'row_html': row_html,
                'payment_id': updated_payment.id

            })

        return JsonResponse({

            'status': 'error',
            'errors': form.errors

        })


@method_decorator(login_required(login_url="user_login"), name="dispatch")
@method_decorator(admin_required, name="dispatch")
class DeletePaymentView(View):

    def post(self, request, payment_id):

        payment = PaymentService.get_payment_by_id(
            payment_id
        )

        PaymentService.delete_payment(
            payment
        )

        return JsonResponse({

            'status': 'success',
            'message': 'Payment deleted successfully'

        })