from django.db import models

class Inventory(models.Model):
  brand = models.CharField(max_length=100)
  model = models.CharField(max_length=100)
  size = models.CharField(max_length=20)
  stock = models.PositiveIntegerField(default=0)
  price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
  category = models.CharField(max_length=10, default="tyre")