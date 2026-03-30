from django.urls import path
from . import views

urlpatterns = [
    path('generate-bill', views.generate_bill, name='generate_bill'),
    path('fetch-bills/<int:bill_id>/', views.fetch_bill_details, name='fetch_bill_details'),
    path('fetch-bills/', views.fetch_bills, name='fetch_bills'),
]
