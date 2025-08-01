from django.db import models

# Create your models here.

class Products (models.Model) :
    name = models.CharField(max_length=150 , blank=False)
    price = models.FloatField(blank=False)
    catogery = models.CharField(max_length=150 , blank=False)
    discription = models.TextField()

class Review (models.Model):
    product_id = models.ForeignKey(Products , on_delete= models.CASCADE , related_name='reviews')
    rating  = models.IntegerField()
    comment = models.TextField()
