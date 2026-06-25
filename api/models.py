from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    rol = models.IntegerField(blank=True, null=True)
    city = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Student'


class Product(models.Model):
    name = models.CharField(max_length=20, blank=True, null=True)
    price = models.IntegerField(blank=True, null=True)
    category = models.CharField(max_length=20, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Product'

