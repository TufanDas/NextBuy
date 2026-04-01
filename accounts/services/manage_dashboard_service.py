from orders.models import Order
from accounts.models import UserProfile

# order count and userProfile for the current user
def get_dashboard_data(user):
    # orders = Order.objects.filter(user=user, is_ordered=True).order_by('created_at')
    orders = Order.objects.order_by('created_at').filter(user_id=user.id, is_ordered=True)   
             
    orders_count = orders.count()

    userprofile = UserProfile.objects.get(user_id=user.id)

    return {
        'order_count': orders_count,
        'userprofile': userprofile
    }