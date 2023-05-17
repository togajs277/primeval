from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from bidangk3s.models import Bidangk3

# Create your models here.

class Lhpp(models.Model):
    nomor = models.CharField(max_length=8, unique=True)
    title = models.CharField(max_length=50)
    bidangk3 = models.ForeignKey(Bidangk3, on_delete=models.SET_NULL, null=True)
    objek = models.CharField(max_length=50, null=True, blank=True)
    file = models.FileField(upload_to='lhpp_ref', null=True, blank=True)
#    folder = models.FilePathField(null=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "lhpp"

    def delete(self, *args, **kwargs):
        self.file.delete()
        #self.cover.delete()
        super().delete(*args, **kwargs)


