from orders.models import OrderProduct


class OrderProductService:

    @staticmethod
    def get_all_order_products():

        return OrderProduct.objects.select_related(

            'order',
            'payment',
            'user',
            'product'

        ).prefetch_related(

            'variations'

        ).all().order_by('-id')

    @staticmethod
    def get_order_product_by_id(order_product_id):

        return OrderProduct.objects.get(
            id=order_product_id
        )

    @staticmethod
    def create_order_product(form):

        return form.save()

    @staticmethod
    def update_order_product(form):

        return form.save()

    @staticmethod
    def delete_order_product(order_product):

        order_product.delete()