from django import forms
from .models import Llegada

class LlegadaForm(forms.ModelForm):
    llegada = forms.DateField(
        widget=forms.DateInput(attrs={'type': 'date'}),
        input_formats=['%Y-%m-%d']
    )

    class Meta:
        model = Llegada
        fields = ['area_solicitante_req', 'articulos', 'almacen', 'estado', 'um', 'cantidad', 'llegada', 'observaciones']
        widgets = {
            'observaciones': forms.Textarea(attrs={'rows': 3}),
        }
