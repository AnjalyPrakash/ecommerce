from itertools import product

from django.shortcuts import render, redirect, get_object_or_404

from homeapp.models import Product
from .models import Cart,Item
from django.core.exceptions import ObjectDoesNotExist


# Create your views here.

def crt_id(request):
    c_id=request.session.session_key
    if not c_id:
        c_id=request.session.create()
    return c_id

def add_cart(request,product_id):
    prod=Product.objects.get(id=product_id)
    # get/create cart

    try:
        ct=Cart.objects.get(cart_id=crt_id(request))
    except Cart.DoesNotExist:
        ct=Cart.objects.create(cart_id=crt_id(request))
        ct.save()

    # get /create item in cart

    try:
        c_items=Item.objects.get(cart=ct,product=prod)

        # Increase quantity only if stock allows
        if c_items.quantity < c_items.product.stock:
            c_items.quantity+=1
        c_items.save()

    except Item.DoesNotExist:
        c_items=Item.objects.create(cart=ct,quantity=1,product=prod)
        c_items.save()

    return redirect('cartdetails')


def min_cart(request,product_id):
    crt=Cart.objects.get(cart_id=crt_id(request))
    prodt=get_object_or_404(Product,id=product_id)
    c_item=Item.objects.get(product=prodt,cart=crt)
    if c_item.quantity>1:
        c_item.quantity-=1
        c_item.save()
    else:
        c_item.delete()
    return redirect('cartdetails')



def cart_details(request,count=0,total=0,ct_items=None):
    try:
        crt=Cart.objects.get(cart_id=crt_id(request))
        ct_items=Item.objects.filter(cart=crt,active=True)
        for i in ct_items:
            total+=(i.product.price * i.quantity)
            count+=i.quantity
    except Cart.DoesNotExist:
        ct_items=[]
    return render(request, 'cart.html',{'ct':ct_items,'total':total,'count':count})


def remove_cart(request,product_id):
    crt=Cart.objects.get(cart_id=crt_id(request))
    prodt=get_object_or_404(Product,id=product_id)
    ct_items=Item.objects.get(product=prodt,cart=crt)
    ct_items.delete()
    return redirect('cartdetails')