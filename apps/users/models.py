from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):

    ROLE_CHOICES = (
        ('customer', 'Customer'),
        ('vendor', 'Vendor'),
        ('admin', 'Admin'),
    )

    role = models.CharField(max_length = 20, choices = ROLE_CHOICES, default = 'customer')

    def __str__(self):
        return self.username
    

class VendorProfile(models.Model):

    user = models.OneToOneField(User, on_delete = models.CASCADE, related_name = 'vendor_profile')
    
    company_name = models.CharField(max_length = 255)
    description = models.TextField(blank = True, null = True)
    contact_no = models.CharField(max_length = 20)
    address = models.CharField(max_length = 255)
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return self.company_name

    