from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
#from .models import Bidangk3

from django.contrib.auth.mixins import LoginRequiredMixin


def home_view(request):
    return render(request, 'home.html')   ## in templates folder
