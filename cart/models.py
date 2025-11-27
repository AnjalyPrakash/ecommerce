from itertools import product

from django.db import models
from homeapp.models import Product

# Create your models here.

class Cart(models.Model):
    cart_id=models.CharField(max_length=300,unique=True)
    date=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.cart_id

class Item(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE)
    quantity=models.IntegerField()
    active=models.BooleanField(default=True)

    def __str__(self):
        return self.product

    def total(self):
        return self.product.price * self.quantity

