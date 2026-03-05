from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Customer(models.Model):
    Live = 0
    Delete = 1
    DELETE_CHOICES = ((Live, 'Live'), (Delete, 'Delete'))
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    phone = models.CharField(max_length=12)
    user = models.OneToOneField(User, on_delete=models.CASCADE,name="customer", null=True, blank=True)
    delete_status = models.IntegerField(default=Live, choices=DELETE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name