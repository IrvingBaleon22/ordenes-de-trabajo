from django.urls import path
from . import views

app_name = 'articulos'

urlpatterns = [
    path('', views.articulo_list, name='articulo_list'),
    path('create/', views.articulo_create, name='articulo_create'),
    path('<int:pk>/edit/', views.articulo_edit, name='articulo_edit'),
    path('<int:pk>/delete/', views.articulo_delete, name='articulo_delete'),
]
