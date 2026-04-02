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

# -------------------------------------------------
from orders.models import Order
from carts.models import CartItem
import datetime


def get_cart_items(user):
    return CartItem.objects.filter(user=user)


def calculate_totals(cart_items):
    total = 0
    quantity = 0

    for item in cart_items:
        total += (item.product.price * item.quantity)
        quantity += item.quantity

    tax = (3 * total) / 100
    grand_total = total + tax

    return {
        "total": total,
        "quantity": quantity,
        "tax": tax,
        "grand_total": grand_total
    }


def create_order(user, cleaned_data, totals, ip):
    """
    Create order with billing info
    """

    order = Order.objects.create(
        user=user,
        first_name=cleaned_data['first_name'],
        last_name=cleaned_data['last_name'],
        phone=cleaned_data['phone'],
        email=cleaned_data['email'],
        addres_line_1=cleaned_data['addres_line_1'],
        addres_line_2=cleaned_data['addres_line_2'],
        city=cleaned_data['city'],
        state=cleaned_data['state'],
        country=cleaned_data['country'],
        order_note=cleaned_data['order_note'],
        order_total=totals['grand_total'],
        tax=totals['tax'],
        ip=ip
    )

    return order


def generate_order_number(order):
    """
    Generate unique order number
    """

    today = datetime.date.today()
    current_date = today.strftime("%Y%d%m")

    order_number = current_date + str(order.id)

    order.order_number = order_number
    order.save()

    return order
# -------------------------------------------------