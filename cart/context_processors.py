from .views import *
from .models import *

def count(request):
    items_count=0
    if 'admin' in request.path:
        return {}
    else:
        try:
            crt = Cart.objects.get(cart_id=crt_id(request))
            citems = Item.objects.all().filter(cart=crt)
            for items in citems:
                items_count+=items.quantity
        except Cart.DoesNotExist:
            items_count=0
    return {'itc':items_count}


