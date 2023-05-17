from django.views import View
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Company

from django.contrib.auth.mixins import LoginRequiredMixin


class CompanyBaseView(View):
    model = Company
    fields = '__all__'
    success_url = reverse_lazy('companies:all')


class CompanyListView(CompanyBaseView, ListView):
    """View to list all films.
    Use the 'film_list' variable in the template
    to access all Company objects"""
    


class CompanyDetailView(CompanyBaseView, DetailView):
    """View to list the details from one film.
    Use the 'film' variable in the template to access
    the specific film here and in the Views below"""
    


class CompanyCreateView(LoginRequiredMixin, CompanyBaseView, CreateView):
    """View to create a new film"""


class CompanyUpdateView(LoginRequiredMixin, CompanyBaseView, UpdateView):
    """View to update a film"""


class CompanyDeleteView(LoginRequiredMixin, CompanyBaseView, DeleteView):
    """View to delete a film"""
