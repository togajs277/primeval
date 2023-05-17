from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Lhpp

from django.contrib.auth.mixins import LoginRequiredMixin


class LhppBaseView(View):
    model = Lhpp
    fields = '__all__'
    success_url = reverse_lazy('lhpps:all')


class LhppListView(LhppBaseView, ListView):
    """View to list all films.
    Use the 'film_list' variable in the template
    to access all Lhpp objects"""


class LhppDetailView(LhppBaseView, DetailView):
    """View to list the details from one film.
    Use the 'film' variable in the template to access
    the specific film here and in the Views below"""


class LhppCreateView(LoginRequiredMixin, LhppBaseView, CreateView):
    """View to create a new film"""


class LhppUpdateView(LoginRequiredMixin, LhppBaseView, UpdateView):
    """View to update a film"""


class LhppDeleteView(LoginRequiredMixin, LhppBaseView, DeleteView):
    """View to delete a film"""
