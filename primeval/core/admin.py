from django.contrib import admin

# Register your models here.
#from . import models
from .models import (
    Bidang_K3, Lhpp, 
#    Equipment, 
    Company, Equipment, Riksa, Suket
    )


admin.site.register(Bidang_K3)
admin.site.register(Lhpp)
#admin.site.register(Equipment)
admin.site.register(Company)
admin.site.register(Equipment)
admin.site.register(Riksa)
admin.site.register(Suket)


class CoreAdmin(admin.ModelAdmin):
    fields = ['title', 'author']