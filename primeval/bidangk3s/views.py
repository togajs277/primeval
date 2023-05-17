from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Bidangk3

from django.contrib.auth.mixins import LoginRequiredMixin


class Bidangk3BaseView(View):
    model = Bidangk3
    fields = '__all__'
    success_url = reverse_lazy('bidangk3s:all')


class Bidangk3ListView(Bidangk3BaseView, ListView):
    """View to list all bidangk3s.
    Use the 'bidangk3_list' variable in the template
    to access all Bidangk3 objects"""


class Bidangk3DetailView(Bidangk3BaseView, DetailView):
    """View to list the details from one film.
    Use the 'film' variable in the template to access
    the specific film here and in the Views below"""


class Bidangk3CreateView(LoginRequiredMixin, Bidangk3BaseView, CreateView):
    """View to create a new film"""


class Bidangk3UpdateView(LoginRequiredMixin, Bidangk3BaseView, UpdateView):
    """View to update a film"""


class Bidangk3DeleteView(LoginRequiredMixin, Bidangk3BaseView, DeleteView):
    """View to delete a film"""
