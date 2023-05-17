from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class Company(models.Model):
    nomor = models.CharField(max_length=4)
    title = models.CharField(max_length=50)
    address = models.CharField(max_length=250, null=True)
    
    def __str__(self):
        return self.title
        
    class Meta:
      db_table = "company"


