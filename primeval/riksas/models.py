from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from equipments.models import Equipment

# Create your models here.

class Riksa(models.Model):
    nomor = models.CharField(max_length=8, unique=True)
    title = models.CharField(max_length=50)
    equipment = models.ForeignKey(Equipment, on_delete=models.SET_NULL, null=True)
    tanggal = models.DateField()
    file = models.FileField(upload_to='riksa', null=True, blank=True)
#    folder = models.FilePathField(null=True)
    
    def __str__(self):
        return self.title
        
    class Meta:
        db_table = "riksa"

    def delete(self, *args, **kwargs):
        self.file.delete()
        #self.cover.delete()
        super().delete(*args, **kwargs)


