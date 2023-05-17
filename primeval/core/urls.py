from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from . import views

urlpatterns = [
    path('', views.home_view, name='home'),

    path('login/', views.login_view, name="login"),
    path('register/', views.register_view, name="register"),
    path('logout/', views.logout_view, name="logout"),

    path('template/', views.template_view, name='template'),

    path('bidang/', views.bidang_view, name='bidang'),
    path('bidang/<int:bidang_id>/', views.bidang_change_view, name='bidang_change'),

    path('lhpp/', views.lhpp_view, name='lhpp'),
    path('lhpp/add/', views.lhpp_add_view, name='lhpp_add'),
    path('lhpp/<int:lhpp_id>/', views.lhpp_change_view, name='lhpp_change'),
    
    path('company/', views.company_view, name='company'),
    path('company/add/', views.company_add_view, name='company_add'),
    path('company/<int:company_id>/', views.company_change_view, name='company_change'),

    path('equipment/', views.equipment_view, name='equipment'),
    path('equipment/add/', views.equipment_add_view, name='equipment_add'),
    path('equipment/<int:equipment_id>/', views.equipment_change_view, name='equipment_change'),

    path('riksa/', views.riksa_view, name='riksa'),
    path('riksa/add/', views.riksa_add_view, name='riksa_add'),
    path('riksa/<int:riksa_id>/', views.riksa_change_view, name='riksa_change'),
    
    path('suket/', views.suket_view, name='suket'),
    path('suket/add/', views.suket_add_view, name='suket_add'),
    path('suket/<int:suket_id>/', views.suket_change_view, name='suket_change'),
    
    path('config/', admin.site.urls, name='config'),

    
]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
