from django import forms
from .models import Articulo

class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = ['articulo_microsip', 'articulo', 'empresa', 'linea', 'um', 'grupo']
        widgets = {
            'articulo_microsip': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Código Microsip'}),
            'articulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del artículo'}),
            'empresa': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Empresa'}),
            'linea': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Línea'}),
            'um': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Unidad de medida'}),
            'grupo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Grupo'}),
        }
