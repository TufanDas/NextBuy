from orders.models import Order


class OrderService:

    @staticmethod
    def get_all_orders():

        return Order.objects.select_related(
            'user',
            'payment'
        ).all().order_by('-id')

    @staticmethod
    def get_order_by_id(order_id):

        return Order.objects.get(id=order_id)

    @staticmethod
    def create_order(form):

        return form.save()

    @staticmethod
    def update_order(form):

        return form.save()

    @staticmethod
    def delete_order(order):

        order.delete()