from django.urls import path
from . import views

app_name = 'lhpps'

urlpatterns = [
    path('/', views.LhppListView.as_view(), name='all'),
    path('create/', views.LhppCreateView.as_view(), name='lhpp_create'),
    path('<int:pk>/detail', views.LhppDetailView.as_view(), name='lhpp_detail'),
    path('<int:pk>/update/', views.LhppUpdateView.as_view(), name='lhpp_update'),
    path('<int:pk>/delete/', views.LhppDeleteView.as_view(), name='lhpp_delete'),

]

