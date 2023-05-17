from django.urls import path
from . import views

app_name = 'suket'

urlpatterns = [
    path('suket/', views.SuketListView.as_view(), name='all'),
    path('suket/create/', views.SuketCreateView.as_view(), name='suket_create'),
    path('suket/<int:pk>/detail', views.SuketDetailView.as_view(), name='suket_detail'),
    path('suket/<int:pk>/update/', views.SuketUpdateView.as_view(), name='suket_update'),
    path('suket/<int:pk>/delete/', views.SuketDeleteView.as_view(), name='suket_delete'),

]

