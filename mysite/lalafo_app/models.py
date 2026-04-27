from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(max_length=32,unique=True)
    category_image = models.ImageField()

class Products(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=32)
    description = models.TextField()
    price = models.PositiveIntegerField()
    phone_number = PhoneNumberField()
    created_date = models.DateTimeField(auto_now_add=True,null=True,blank=True)
    product_image = models.ImageField(upload_to='images',null=True,blank=True)

