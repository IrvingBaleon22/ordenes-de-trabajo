from django.urls import path
from . import views

app_name = 'consulta'

urlpatterns = [
    path('', views.consulta_list, name='consulta_list'),
    path('create/', views.consulta_create, name='consulta_create'),
    path('tracking/', views.consulta_tracking, name='consulta_tracking'),
    path('<int:pk>/', views.consulta_detail, name='consulta_detail'),
    path('<int:pk>/edit/', views.consulta_edit, name='consulta_edit'),
    path('<int:pk>/delete/', views.consulta_delete, name='consulta_delete'),
    path('<int:pk>/update_status/', views.consulta_update_status, name='consulta_update_status'),
    path('<int:pk>/add_comment/', views.add_comment, name='add_comment'),
    path('<int:pk>/add_purchase_item/', views.add_purchase_item, name='add_purchase_item'),
    path('<int:pk>/add_attachment/', views.add_attachment, name='add_attachment'),
]
