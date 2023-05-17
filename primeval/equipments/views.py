from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Equipment

from django.contrib.auth.mixins import LoginRequiredMixin


class EquipmentBaseView(View):
    model = Equipment
    fields = '__all__'
    success_url = reverse_lazy('equipments:all')


class EquipmentListView(EquipmentBaseView, ListView):
    """View to list all films.
    Use the 'film_list' variable in the template
    to access all Equipment objects"""


class EquipmentDetailView(EquipmentBaseView, DetailView):
    """View to list the details from one film.
    Use the 'film' variable in the template to access
    the specific film here and in the Views below"""


class EquipmentCreateView(LoginRequiredMixin, EquipmentBaseView, CreateView):
    """View to create a new film"""


class EquipmentUpdateView(LoginRequiredMixin, EquipmentBaseView, UpdateView):
    """View to update a film"""


class EquipmentDeleteView(LoginRequiredMixin, EquipmentBaseView, DeleteView):
    """View to delete a film"""
