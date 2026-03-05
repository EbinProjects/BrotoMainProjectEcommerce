from django.db import models
from Customers.models import Customer
from Product.models import Product
# Create your models here.

class Order(models.Model):
    Live = 0
    Delete = 1
    DELETE_CHOICES = ((Live, 'Live'), (Delete, 'Delete'))
    CART_STAGE = 0
    PLACED_STAGE = 1
    SHIPPED_STAGE = 2  5
    DELIVERED_STAGE = 3
    REJECTED_STAGE = 4
    ORDER_STAGE_CHOICES = ((CART_STAGE, 'Cart'), (PLACED_STAGE, 'Placed'), (SHIPPED_STAGE, 'Shipped'), (DELIVERED_STAGE, 'Delivered'), (REJECTED_STAGE, 'Rejected'))
    order_status = models.IntegerField(default=CART_STAGE, choices=ORDER_STAGE_CHOICES)
    onwer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    delete_status = models.IntegerField(default=Live, choices=DELETE_CHOICES)

    def __str__(self):
        return f"{self.quantity} x {self.product.name}"
    
class OrderItem(models.Model):
    
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='order_items')
    quantity = models.PositiveIntegerField(default=1)