from django.urls import path
from . import views

urlpatterns = [
    path('fetch-inventory', views.fetch_inventory, name='fetch_inventory'),
    path('add-to-inventory', views.add_to_inventory, name='add_to_inventory'),
    path('update-stock', views.update_stock, name='update_stock'),
]
