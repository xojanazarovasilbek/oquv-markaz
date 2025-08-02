from django.db import models

# Create your models here.

class Oquvmarkaz(models.Model):
    name = models.CharField(max_length=100)
    desc = models.TextField()
    author = models.CharField(max_length=75)
    price= models.DecimalField(max_digits=14,decimal_places=2)


    def __str__(self):
        return self.name


