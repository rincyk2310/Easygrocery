from django.db import models
from webapp.models import ContactDb


# Create your models here.
class CategoryDb(models.Model):
    categoryname = models.CharField(max_length=100)
    Description = models.TextField()
    categoryimage=models.ImageField(upload_to='categories')


    def __str__(self):
        return self.categoryname


class ProductDb(models.Model):
    category = models.ForeignKey(CategoryDb, on_delete=models.CASCADE)
    productname = models.CharField(max_length=100,unique=True)
    price=models.IntegerField()
    Description=models.TextField()
    productimage=models.ImageField(upload_to='products')


    def __str__(self):
        return self.productname


class ServiceDb(models.Model):
    servicename = models.CharField(max_length=100)
    Description = models.TextField()
    serviceimage=models.ImageField(upload_to='services')
    def __str__(self):
        return self.servicename