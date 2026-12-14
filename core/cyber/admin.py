from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Transaction)
admin.site.register(Service)
admin.site.register(StockItem)
admin.site.register(StockLog)
admin.site.register(Profile)
