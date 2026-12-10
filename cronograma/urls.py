from django.urls import path
from . import views

app_name = 'cronograma'

urlpatterns = [
    path('', views.cronograma_list, name='cronograma_list'),
    path('<int:pk>/', views.cronograma_detail, name='cronograma_detail'),
    path('<int:pk>/pdf/', views.generar_pdf_entrega, name='generar_pdf_entrega'),
]

