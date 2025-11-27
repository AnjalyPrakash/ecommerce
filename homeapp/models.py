from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=120, unique=True)


    def __str__(self):
        return self.name

    def get_url(self):
        return reverse('prod',args=self.slug)

class Product(models.Model):
    name=models.CharField(max_length=150,unique=True)
    slug=models.SlugField(max_length=150,unique=True)
    image=models.ImageField(upload_to='product_images')
    price=models.IntegerField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    description=models.TextField()
    stock=models.IntegerField()
    available=models.BooleanField()

    def __str__(self):
        return self.name

    def get_url(self):
        return reverse('detail',args=[self.category.slug, self.slug])