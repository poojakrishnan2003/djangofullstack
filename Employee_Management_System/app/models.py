from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    password=models.CharField(max_length=100)
    salary=models.FloatField()
    department=models.CharField(max_length=100)
    is_blocked=models.BooleanField(default=False)   
    