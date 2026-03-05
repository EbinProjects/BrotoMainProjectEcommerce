from django.db import models

# Create your models here.


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=100)
    subtitle = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='site_settings/')
    contact_email = models.EmailField()
    contact_phone = models.CharField(max_length=20)
    address = models.TextField()

    def __str__(self):
        return self.site_name
