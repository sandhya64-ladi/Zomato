from django.db import models
import datetime
# Create your models here.
class Product(models.Model):
    TYPES=[
        ('NV','NON-VEG'),
        ('VEG','VEG'),
        ('ICE CREAM','ICE CREAM'),
        ('SEA','SEA'),
        ('CAKES','CAKES'),
        ('DRINKS','DRINKS'),
        ('TIFFINS','TIFFINS')
    ]
    proId=models.IntegerField()
    proName=models.CharField(max_length=100)
    proPrice=models.IntegerField()
    proCate=models.CharField(max_length=100,choices=TYPES)

class Order(models.Model):
    ordId=models.IntegerField()
    ordQua=models.IntegerField()
    ordDate=models.DateField()

class Customer(models.Model):
    cusId=models.IntegerField()
    cusName=models.CharField(max_length=100)
    cusEmail=models.EmailField(unique=True)
    cusAddress=models.CharField(max_length=200)
