from django.db import models
from phonenumber_field.modelfields import PhoneNumberField



class Category(models.Model):
    category_name = models.CharField(max_length=32,unique=True)
    category_image = models.ImageField(upload_to='images')

    def __str__(self):
        return self.category_name

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    description = models.TextField()
    price = models.PositiveIntegerField()
    phone_number = PhoneNumberField(region='KG',default='+996')
    created_date = models.DateTimeField(auto_now_add=True)
    product_image = models.ImageField(upload_to='images')

    def __str__(self):
        return self.product_name
