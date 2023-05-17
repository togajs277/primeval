from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.
class Bidangk3(models.Model):
    nomor = models.CharField(max_length=8, unique=True)
    title = models.CharField(max_length=50)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "bidangk3"


