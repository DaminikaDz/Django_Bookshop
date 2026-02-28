from django.db import models
from .models import Order

def cart_item_count(request):
    if request.user.is_authenticated:
        order = Order.get_cart_for_user(request.user)
        count = order.items.aggregate(total_qty=models.Sum('quantity'))['total_qty'] if order else 0
    else:
        count = 0
    return {'cart_item_count': count or 0}
