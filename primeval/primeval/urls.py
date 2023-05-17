"""primeval URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path, include
from django.contrib import admin
from django.contrib.auth import views as auth_views
#from users import views as user_views
from . import views

urlpatterns = [
#    path('', include('core.urls')),
#    path('admin/', admin.site.urls, name='admin'),
#    path("accounts/", include("django.contrib.auth.urls")),

#    path('signup/', user_views.signup, name='signup'),
#    path('login/', auth_views.LoginView.as_view(template_name="accounts/login.html"), name='login'),
#    path('logout/', auth_views.LogoutView.as_view(template_name="accounts/logout.html"), name='logout'),

    path('', views.home_view, name='home'),
    path('bidangk3', include('bidangk3s.urls')),
    path('company', include('companies.urls')),
    path('equipment', include('equipments.urls')),
    path('lhpp', include('lhpps.urls')),
    path('riksa', include('riksas.urls')),
    path('suket', include('sukets.urls')),

    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), 

]

