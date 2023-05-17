from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Suket

from django.contrib.auth.mixins import LoginRequiredMixin


class SuketBaseView(View):
    model = Suket
    fields = '__all__'
    success_url = reverse_lazy('sukets:all')


class SuketListView(SuketBaseView, ListView):
    """View to list all films.
    Use the 'film_list' variable in the template
    to access all Suket objects"""


class SuketDetailView(SuketBaseView, DetailView):
    """View to list the details from one film.
    Use the 'film' variable in the template to access
    the specific film here and in the Views below"""


class SuketCreateView(LoginRequiredMixin, SuketBaseView, CreateView):
    """View to create a new film"""


class SuketUpdateView(LoginRequiredMixin, SuketBaseView, UpdateView):
    """View to update a film"""


class SuketDeleteView(LoginRequiredMixin, SuketBaseView, DeleteView):
    """View to delete a film"""
