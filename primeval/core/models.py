from django.db import models

# Create your models here.
class Bidang_K3(models.Model):
    number = models.CharField(max_length=8, unique=True)
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "bidang_k3"


class Lhpp(models.Model):
    number = models.CharField(max_length=8, unique=True)
    name = models.CharField(max_length=50)
    bidang_k3 = models.ForeignKey('Bidang_K3', on_delete=models.SET_NULL, null=True)
    objek = models.CharField(max_length=50, null=True, blank=True)
    file = models.FileField(upload_to='lhpp_ref', null=True, blank=True)
#    folder = models.FilePathField(null=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "lhpp"

    def delete(self, *args, **kwargs):
        self.file.delete()
        #self.cover.delete()
        super().delete(*args, **kwargs)


#class Equipment(models.Model):
#    '''this is the refrenced equipment. This defines the
#    structure of equipment classification
#    '''
#    number = models.CharField(max_length=8, unique=True)
#    name = models.CharField(max_length=50)
##    bidang_k3 = models.ForeignKey('Bidang_K3', on_delete=models.SET_NULL, null=True)
#    lhpp = models.ForeignKey('Lhpp', on_delete=models.SET_NULL, null=True)
#    classification = models.CharField(max_length=250, null=True)
#    regulation = models.CharField(max_length=250, null=True)
#    
#    def __str__(self):
#        return self.name
#        
#    class Meta:
#      db_table = "equipment"


class Company(models.Model):
    number = models.CharField(max_length=4)
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=250, null=True)
    
    def __str__(self):
        return self.name
        
    class Meta:
      db_table = "company"


class Equipment(models.Model):
    '''this is the real equipment the company has.
    This app is aimed to manage its certification validity information'''
    number = models.CharField(max_length=4)
    name = models.CharField(max_length=50)
    part_number = models.CharField(max_length=50, null=True)
    serial_number = models.CharField(max_length=50, null=True)
    manufacturer = models.CharField(max_length=50, null=True)
#    equipment = models.ForeignKey('Equipment', on_delete=models.CASCADE)
    lhpp = models.ForeignKey('Lhpp', on_delete=models.SET_NULL, null=True)
    company = models.ForeignKey('Company', on_delete=models.SET_NULL, null=True)
    branch = models.CharField(max_length=50, null=True)
    plant = models.CharField(max_length=50, null=True)
    department = models.CharField(max_length=50, null=True)
    location = models.CharField(max_length=150, null=True)
    
    def __str__(self):
        return self.name
        
    class Meta:
        db_table = "equipment"
      

class Riksa(models.Model):
    number = models.CharField(max_length=8, unique=True)
    name = models.CharField(max_length=50)
    equipment = models.ForeignKey('Equipment', on_delete=models.SET_NULL, null=True)
    tanggal = models.DateField()
    file = models.FileField(upload_to='riksa', null=True, blank=True)
#    folder = models.FilePathField(null=True)
    
    def __str__(self):
        return self.name
        
    class Meta:
        db_table = "riksa"

    def delete(self, *args, **kwargs):
        self.file.delete()
        #self.cover.delete()
        super().delete(*args, **kwargs)


class Suket(models.Model):
    number = models.CharField(max_length=8, unique=True)
    name = models.CharField(max_length=50)
    institusi = models.CharField(max_length=50)
    tanggal = models.DateField()
    berlaku = models.DateField()
    riksa = models.ForeignKey('Riksa', on_delete=models.SET_NULL, null=True)
    file = models.FileField(upload_to='suket', null=True, blank=True)
#    folder = models.FilePathField(null=True)
    
    def __str__(self):
        return self.name
        
    class Meta:
        db_table = "suket"

    def delete(self, *args, **kwargs):
        self.file.delete()
        #self.cover.delete()
        super().delete(*args, **kwargs)

