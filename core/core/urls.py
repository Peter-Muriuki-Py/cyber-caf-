
from django.contrib import admin
from django.urls import path,include
from rest_framework.routers import DefaultRouter
from cyber.views import ServiceViewset, TransactionViewset



router = DefaultRouter()
router.register('service', ServiceViewset)
router.register('transactions', TransactionViewset)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/',include(router.urls)),
]
