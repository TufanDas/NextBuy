from carts.models import CartItem


class CartItemService:

    @staticmethod
    def get_all_cart_items():

        return CartItem.objects.select_related(
            'user',
            'product',
            'cart'
        ).prefetch_related(
            'variations'
        ).all().order_by('-id')

    @staticmethod
    def get_cart_item_by_id(cart_item_id):

        return CartItem.objects.get(id=cart_item_id)

    @staticmethod
    def create_cart_item(form):

        return form.save()

    @staticmethod
    def update_cart_item(form):

        return form.save()

    @staticmethod
    def delete_cart_item(cart_item):

        cart_item.delete()