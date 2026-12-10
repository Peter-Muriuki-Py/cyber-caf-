from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Service(models.Model):
    name= models.CharField(max_length=100)
    price = models.DecimalField(max_digits=18, decimal_places=2)
    
class Transaction(models.Model):
    user = models.ForeignKey(User, on_delete=models.PROTECT)
    service = models.ForeignKey(Service, on_delete=models.PROTECT)
    
    git config --global user.email "pm291987@gmail.com"