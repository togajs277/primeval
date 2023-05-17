from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from companies.models import Company
from lhpps.models import Lhpp

# Create your models here.

class Equipment(models.Model):
    '''this is the real equipment each company has.
    This app is aimed to manage its certification validity information'''
    nomor = models.CharField(max_length=4)
    title = models.CharField(max_length=50)
    part_number = models.CharField(max_length=50, null=True)
    serial_number = models.CharField(max_length=50, null=True)
    manufacturer = models.CharField(max_length=50, null=True)
#    equipment = models.ForeignKey('Equipment', on_delete=models.CASCADE)
    lhpp = models.ForeignKey(Lhpp, on_delete=models.SET_NULL, null=True)
    company = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True)
    branch = models.CharField(max_length=50, null=True)
    plant = models.CharField(max_length=50, null=True)
    department = models.CharField(max_length=50, null=True)
    location = models.CharField(max_length=150, null=True)
    
    def __str__(self):
        return self.title
        
    class Meta:
        db_table = "equipment"
      

