import decimal
from django.db import models
from inventory.models import Inventory

class Bill(models.Model):
    client_name = models.CharField(max_length=255)
    mobile = models.CharField(max_length=20)
    address = models.TextField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    
class BillItem(models.Model):
    bill = models.ForeignKey(Bill, on_delete=models.CASCADE, related_name='bill_items')
    inventory_item = models.ForeignKey(Inventory, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def save(self, *args, **kwargs):
        self.amount = self.quantity * self.inventory_item.price

        bill = self.bill
        
        if not isinstance(bill.total_amount, decimal.Decimal):
            bill.total_amount = decimal.Decimal(0.00)
        
        print(bill.total_amount)
        
        bill.total_amount = bill.total_amount + self.amount
        bill.save()

        super().save(*args, **kwargs)
