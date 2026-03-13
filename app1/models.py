from django.db import models

# Create your models here.

class Contact(models.Model):
    name=models.CharField(max_length=25)
    phnno=models.CharField(max_length=10)
    email=models.CharField(max_length=25)
    messages=models.CharField(max_length=100)

