from orders.models import Payment


class PaymentService:

    @staticmethod
    def get_all_payments():

        return Payment.objects.select_related(
            'user'
        ).all().order_by('-id')

    @staticmethod
    def get_payment_by_id(payment_id):

        return Payment.objects.get(id=payment_id)

    @staticmethod
    def create_payment(form):

        return form.save()

    @staticmethod
    def update_payment(form):

        return form.save()

    @staticmethod
    def delete_payment(payment):

        payment.delete()