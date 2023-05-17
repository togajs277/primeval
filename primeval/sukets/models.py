from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from riksas.models import Riksa

# Create your models here.

class Suket(models.Model):
    nomor = models.CharField(max_length=8, unique=True)
    title = models.CharField(max_length=50)
    institusi = models.CharField(max_length=50)
    tanggal = models.DateField()
    berlaku = models.DateField()
    riksa = models.ForeignKey(Riksa, on_delete=models.SET_NULL, null=True)
    file = models.FileField(upload_to='suket', null=True, blank=True)
#    folder = models.FilePathField(null=True)
    
    def __str__(self):
        return self.title
        
    class Meta:
        db_table = "suket"

    def delete(self, *args, **kwargs):
        self.file.delete()
        #self.cover.delete()
        super().delete(*args, **kwargs)

