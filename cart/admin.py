from django.contrib import admin
from .models import *
# Register your models here.

# class CartAdmin(admin.ModelAdmin):
#     prepopulated_fields = {'slug':('name',)}
admin.site.register(Cart)

admin.site.register(Item)