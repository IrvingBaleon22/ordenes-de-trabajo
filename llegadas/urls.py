from django.urls import path
from . import views

app_name = 'llegadas'

urlpatterns = [
    path('', views.llegada_list, name='llegada_list'),
    path('create/', views.llegada_create, name='llegada_create'),
    path('<int:pk>/edit/', views.llegada_edit, name='llegada_edit'),
    path('<int:pk>/delete/', views.llegada_delete, name='llegada_delete'),
]
