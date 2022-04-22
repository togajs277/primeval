from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('template/', views.template_view, name='template'),
    path('company/', views.company_view, name='company'),
    path('equipment/', views.equipment_view, name='equipment'),
    path('riksa/', views.riksa_view, name='riksa'),
    path('suket/', views.suket_view, name='suket'),
    path('config/', admin.site.urls, name='config'),

    path('equipment/<int:equipment_id>/change/', views.equipment_change_view, name='equipment_change'),

    path('test/', views.test_view, name='test'),

    path('login/', views.login_view, name="login"),
#    path('login/', auth_views.LoginView.as_view(redirect_authenticated_user=True), name='login'),
    path('register/', views.register_view, name="register"),
    path('logout/', views.logout_view, name="logout"),


    
]
