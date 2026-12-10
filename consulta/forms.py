from django import forms
from .models import Consulta, Comment, PurchaseItem, DocumentAttachment, StatusChangeHistory

class ConsultaForm(forms.ModelForm):
    class Meta:
        model = Consulta
        exclude = ['creado_por', 'recibida_por', 'modificado_por', 'creado', 'modificado']
        widgets = {
            'fecha_emision': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'fecha_recibo': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'fecha_termino': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Escribe tu comentario aquí...'}),
        }

class PurchaseItemForm(forms.ModelForm):
    class Meta:
        model = PurchaseItem
        fields = ['description', 'quantity', 'unit_price']
        widgets = {
            'description': forms.TextInput(attrs={'placeholder': 'Descripción del artículo'}),
            'quantity': forms.NumberInput(attrs={'min': 1}),
            'unit_price': forms.NumberInput(attrs={'step': '0.01', 'min': '0'}),
        }

class DocumentAttachmentForm(forms.ModelForm):
    class Meta:
        model = DocumentAttachment
        fields = ['file']

class StatusChangeForm(forms.Form):
    new_status = forms.ChoiceField(
        choices=[
            ('activa', 'Activa'),
            ('pendiente', 'Pendiente'),
            ('completada', 'Completada'),
            ('cancelada', 'Cancelada'),
        ],
        label="Nuevo Estado"
    )
    notes = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'placeholder': 'Notas sobre el cambio de estado (opcional)'}),
        required=False,
        label="Notas"
    )
