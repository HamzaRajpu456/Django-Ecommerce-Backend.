from django.db import models
from django.conf import settings
from apps.orders.models import Order



# Create your models here.


class Payment(models.Model):

    STATUS_CHOICES = (

        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed',  'Failed'),

    )

    order = models.OneToOneField(Order, on_delete = models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete = models.CASCADE)
    amount = models.DecimalField(max_digits = 10, decimal_places = 2)
    status = models.CharField(max_length = 20, choices = STATUS_CHOICES, default = 'pending')
    transaction_id = models.CharField(max_length = 100, blank = True, null = True)
    created_at = models.DateTimeField(auto_now_add = True)
