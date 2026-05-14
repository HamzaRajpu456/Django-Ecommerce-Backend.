from django.db import models
from django.conf import settings
from apps.products.models import Product



# Create your models here.


class Order(models.Model):


    STATUS_CHOICES =  (

        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),

    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    status = models.CharField(max_length = 20, choices = STATUS_CHOICES, default = 'pending')
    total_price = models.DecimalField(max_digits = 10, decimal_places = 2, default = 0)
    created_at = models.DateTimeField(auto_now_add = True)


class OrderItem(models.Model):

    order = models.ForeignKey(Order, on_delete = models.CASCADE, related_name = 'items')
    product = models.ForeignKey(Product, on_delete = models.CASCADE)
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits = 10, decimal_places = 2)
    

