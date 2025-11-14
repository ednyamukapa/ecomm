from django.db import models
from django.contrib.auth.models import User


# Create your models here.
class Customer(models.Model):
    user = models.OneToOneField(User, null=False, blank=False, on_delete=models.CASCADE)

    phone = models.CharField(max_length=12, blank=False)

    def __str__(self):
        return self.user.username


class Category(models.Model):
    category = models.CharField(max_length=200)

    def __str__(self):
        return self.category


class Product(models.Model):
    name = models.CharField(max_length=100)
    pcategory = models.ForeignKey('Category', on_delete=models.CASCADE)
    description = models.TextField()
    price = models.FloatField(default=0.00)
    quantity = models.IntegerField(default=0)
    img = models.ImageField(upload_to='images/')

    def add_to_cart(self):
        return reverse('core:add-to-cart', kwargs={
            'pk': self.pk

        })

    def __str__(self):
        return self.name


