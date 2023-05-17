from django.urls import path
from . import views

app_name = 'sukets'

urlpatterns = [
    path('', views.SuketListView.as_view(), name='all'),
    path('create/', views.SuketCreateView.as_view(), name='suket_create'),
    path('<int:pk>/detail', views.SuketDetailView.as_view(), name='suket_detail'),
    path('<int:pk>/update/', views.SuketUpdateView.as_view(), name='suket_update'),
    path('<int:pk>/delete/', views.SuketDeleteView.as_view(), name='suket_delete'),

]

