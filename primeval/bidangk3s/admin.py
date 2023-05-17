from django.contrib import admin

# Register your models here.
#from . import models
from .models import (Bidangk3)


admin.site.register(Bidangk3)


class CoreAdmin(admin.ModelAdmin):
    fields = ['number', 'title']