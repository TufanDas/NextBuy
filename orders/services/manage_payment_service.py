from orders.models import Order, Payment, OrderProduct
from carts.models import CartItem
from store.models import Product


def get_order(user, order_number):
    return Order.objects.get(
        user=user,
        is_ordered=False,
        order_number=order_number
    )


def create_payment(user, body, order):
    payment = Payment.objects.create(
        user=user,
        payment_id=body['transID'],
        payment_method=body['payment_method'],
        amount_paid=order.order_total,
        status=body['status']
    )
    return payment


def update_order(order, payment):
    order.payment = payment
    order.is_ordered = True
    order.save()
    return order


def move_cart_items_to_order(user, order, payment):
    cart_items = CartItem.objects.filter(user=user)

    for item in cart_items:
        order_product = OrderProduct.objects.create(
            order=order,
            payment=payment,
            user_id=user.id,
            product_id=item.product.id,
            quantity=item.quantity,
            product_price=item.product.price,
            ordered=True
        )

        # copy variations
        variations = item.variations.all()
        order_product.variations.set(variations)
        order_product.save()

        # reduce stock
        product = Product.objects.get(id=item.product.id)
        product.stock -= item.quantity
        product.save()


def clear_cart(user):
    CartItem.objects.filter(user=user).delete()