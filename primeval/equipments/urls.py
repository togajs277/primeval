from django.urls import path
from . import views

app_name = 'equipments'

urlpatterns = [
    path('/', views.EquipmentListView.as_view(), name='all'),
    path('create/', views.EquipmentCreateView.as_view(), name='equipment_create'),
    path('<int:pk>/detail', views.EquipmentDetailView.as_view(), name='equipment_detail'),
    path('<int:pk>/update/', views.EquipmentUpdateView.as_view(), name='equipment_update'),
    path('<int:pk>/delete/', views.EquipmentDeleteView.as_view(), name='equipment_delete'),

]

