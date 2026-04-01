from ..models import Order, OrderProduct

def get_user_orders(user):
    order = Order.objects.filter(user=user, is_ordered=True).order_by('created_at')
    return order

def get_user_orders_count(user):
    return get_user_orders(user).count()

def get_order_by_order_id(order_id):
    return OrderProduct.objects.filter(order__order_number=order_id)


def get_order_by_id(order_id):
    return Order.objects.get(order_number=order_id)