from django.db import models

# Create your models here.

class Employee(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    departement = models.CharField(max_length=50)
    salary = models.DecimalField(max_digits=10,decimal_places=2)
    created_at = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now= True)
    
    
    
    def __str_(self):
        return self.name



        