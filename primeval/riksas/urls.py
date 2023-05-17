from django.urls import path
from . import views

app_name = 'riksas'

urlpatterns = [
    path('/', views.RiksaListView.as_view(), name='all'),
    path('create/', views.RiksaCreateView.as_view(), name='riksa_create'),
    path('<int:pk>/detail', views.RiksaDetailView.as_view(), name='riksa_detail'),
    path('<int:pk>/update/', views.RiksaUpdateView.as_view(), name='riksa_update'),
    path('<int:pk>/delete/', views.RiksaDeleteView.as_view(), name='riksa_delete'),

]

