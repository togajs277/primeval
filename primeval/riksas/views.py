from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Riksa

from django.contrib.auth.mixins import LoginRequiredMixin


class RiksaBaseView(View):
    model = Riksa
    fields = '__all__'
    success_url = reverse_lazy('riksas:all')


class RiksaListView(RiksaBaseView, ListView):
    """View to list all films.
    Use the 'film_list' variable in the template
    to access all Riksa objects"""


class RiksaDetailView(RiksaBaseView, DetailView):
    """View to list the details from one film.
    Use the 'film' variable in the template to access
    the specific film here and in the Views below"""


class RiksaCreateView(LoginRequiredMixin, RiksaBaseView, CreateView):
    """View to create a new film"""


class RiksaUpdateView(LoginRequiredMixin, RiksaBaseView, UpdateView):
    """View to update a film"""


class RiksaDeleteView(LoginRequiredMixin, RiksaBaseView, DeleteView):
    """View to delete a film"""
