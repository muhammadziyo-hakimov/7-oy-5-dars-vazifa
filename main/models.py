from django.db import models

class Movie(models.Model):
    name = models.CharField(max_length=150)
    desc = models.TextField()
    producer = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

class Product(models.Model):
    name = models.CharField(max_length=200)
    desc = models.TextField()
    price = models.PositiveSmallIntegerField()
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    

