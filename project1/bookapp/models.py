from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Language(models.Model):
    Language=models.CharField(max_length=100)
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return self.Language


class Products(models.Model):
    product_name=models.CharField(max_length=100)
    price=models.PositiveIntegerField()
    Language=models.ForeignKey(Language,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='image',null=True)
    description=models.CharField(max_length=500)
    brief_description=models.CharField(max_length=1500)
    other=models.CharField(max_length=100)
    Publication_date = models.DateField(null=True, blank=True)
    Best_Sellers_Rank = models.PositiveIntegerField(default=0)
    Reading_age = models.CharField(max_length=100, blank=True)
    ISBN_10 = models.CharField(max_length=10, blank=True)
    ISBN_13 = models.CharField(max_length=13, blank=True)
    
    
    def __str__(self):
            return self.product_name

class Carts(models.Model):
     user=models.ForeignKey(User,on_delete=models.CASCADE)
     product=models.ForeignKey(Products,on_delete=models.CASCADE)
     quantity=models.PositiveIntegerField(default=1)
     options=(
          ('in-cart','in-cart'),
          ('cancelled','cancelled'),
          ('order-placed','order-placed'),
          
     )
     status=models.CharField(max_length=100,choices=options,default='in-cart')



class Orders(models.Model):
     user=models.ForeignKey(User,on_delete=models.CASCADE)
     cart=models.ForeignKey(Carts,on_delete=models.CASCADE)
     order_date=models.DateTimeField(auto_now_add=True)
     address=models.TextField(max_length=225)
     email=models.EmailField()
     options=(
          ('order-placed','order-placed'),
          ('cancelled','cancelled'),
          ('dispatched','dispatched'),
          ('delivered','delivered')
    )
     status=models.CharField(max_length=100,choices=options,default='order-placed')

