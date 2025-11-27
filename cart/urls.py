from django.urls import path
from .import views

urlpatterns=[
    path('cartdetails/',views.cart_details,name='cartdetails'),
    path('add/<int:product_id>',views.add_cart,name='addcart'),
    path('d_cart/<int:product_id>',views.min_cart,name='d_cart'),
    path('remove_cart/<int:product_id>',views.remove_cart,name='remove_cart')
]