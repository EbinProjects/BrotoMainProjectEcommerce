from symtable import Class

from django.db import models

# Create your models here.


class Product(models.Model):
    Live = 0
    Delete = 1
    DELETE_CHOICES = ((Live, 'Live'), (Delete, 'Delete'))
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField()
    image = models.ImageField(upload_to='product_images/')
    priority = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted_at = models.DateTimeField(null=True, blank=True)
    delete_status = models.IntegerField(default=Live, choices=DELETE_CHOICES)

    def __str__(self):
        return self.name
