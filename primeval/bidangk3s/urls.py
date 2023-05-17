from django.urls import path
from . import views

app_name = 'bidangk3s'

urlpatterns = [
    path('/', views.Bidangk3ListView.as_view(), name='all'),
    path('create/', views.Bidangk3CreateView.as_view(), name='bidangk3_create'),
    path('<int:pk>/detail', views.Bidangk3DetailView.as_view(), name='bidangk3_detail'),
    path('<int:pk>/update/', views.Bidangk3UpdateView.as_view(), name='bidangk3_update'),
    path('<int:pk>/delete/', views.Bidangk3DeleteView.as_view(), name='bidangk3_delete'),

]

