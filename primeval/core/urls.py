from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('test/', views.test_view, name='test'),

    path('', views.home_view, name='home'),

    path('login/', views.login_view, name="login"),
    path('register/', views.register_view, name="register"),
    path('logout/', views.logout_view, name="logout"),

    path('template/', views.template_view, name='template'),
    path('bidang/<int:bidang_id>/', views.bidang_change_view, name='bidang_change'),
    path('lhpp/<int:lhpp_id>/', views.lhpp_change_view, name='lhpp_change'),
    
    path('company/', views.company_view, name='company'),
    path('company/<int:company_id>/', views.company_change_view, name='company_change'),

    path('equipment/', views.equipment_view, name='equipment'),
    path('equipment/<int:equipment_id>/', views.equipment_change_view, name='equipment_change'),

    path('riksa/', views.riksa_view, name='riksa'),
    path('riksa/<int:riksa_id>/', views.riksa_change_view, name='riksa_change'),
    
    path('suket/', views.suket_view, name='suket'),
    path('suket/<int:suket_id>/', views.suket_change_view, name='suket_change'),
    
    path('config/', admin.site.urls, name='config'),




    
]
