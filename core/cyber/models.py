from django.db import models
from django.contrib.auth.models import User
# Create your models here
# 

class Profile(models.Model):
    ROLE_CHOICES = [
        ('Owner','O'),
        ('Attendant','A'),
    ]
    user = models.OneToOneField(User, on_delete= models.CASCADE, related_name='profile')
    role = models.CharField(choices=ROLE_CHOICES, max_length=20, default='Attendant')
    
    def __str__(self):
        return f'{self.user.username} {(self.role)}'
class Service(models.Model):
    name= models.CharField(max_length=100)
    price = models.DecimalField(max_digits=18, decimal_places=2)
    
class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    payment_methods = {
        "C": "Cash",
        "M":"Mpesa",
    }
    payment_method = models.CharField(max_length=1, choices=payment_methods)
    mpesa_code = models.CharField(max_length=20,blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
class StockItem(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.IntegerField(default=0)
    reorder_level = models.IntegerField(default=5)

class StockLog(models.Model):
    stockitem = models.ForeignKey(StockItem, on_delete=models.PROTECT)
    changeamount = models.IntegerField()
    reason = models.CharField(max_length=200)