from orders.models import Order, OrderProduct, Payment


def get_order(order_number):
    return Order.objects.get(
        order_number=order_number,
        is_ordered=True
    )


def get_ordered_products(order):
    return OrderProduct.objects.filter(order_id=order.id)


def get_payment(payment_id):
    return Payment.objects.get(payment_id=payment_id)


def calculate_subtotal(ordered_products):
    subtotal = 0

    for item in ordered_products:
        subtotal += item.product_price * item.quantity

    return subtotal