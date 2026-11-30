from django.db.models import Sum
from bookapp.models import Carts
def cart_count_context(request):
    if request.user.is_authenticated:
        count = Carts.objects.filter(
            user=request.user,
            status='in-cart'
        ).aggregate(total=Sum('quantity'))['total'] or 0
    else:
        count = 0

    return {'count': count}