from django.db import models

# Create your models here.
class ContactDb(models.Model):
    name=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField(max_length=100)
    message=models.TextField(max_length=100,null=True)

    def __str__(self):
        return self.name


class RegisterDb(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField(max_length=100)
    password=models.CharField(max_length=100,null=True,blank=True)
    confirm_password=models.CharField(max_length=100,null=True,blank=True)
    def __str__(self):
        return self.username

class CartDb(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    ProductName=models.CharField(max_length=100,null=True,blank=True)
    quantity=models.IntegerField(null=True,blank=True)
    price=models.IntegerField(null=True,blank=True)
    total=models.IntegerField(null=True,blank=True)
    product_image=models.ImageField(upload_to="cart images",null=True,blank=True)


class OrderDb(models.Model):
    first_name=models.CharField(max_length=100,null=True,blank=True)
    last_name=models.CharField(max_length=100,null=True,blank=True)
    email=models.EmailField(max_length=100)
    place=models.CharField(max_length=100,null=True,blank=True)
    address=models.CharField(max_length=100,null=True,blank=True)
    mobile=models.IntegerField(max_length=100,null=True,blank=True)
    total=models.IntegerField(null=True,blank=True)
