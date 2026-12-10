from django import forms
from django.contrib.auth.models import User
from .models import OrdenTrabajo, Repuesto, AdjuntoOrden, AreaInvolucrada, ActividadArea


class OrdenTrabajoForm(forms.ModelForm):
    """Formulario para crear y editar órdenes de trabajo"""
    
    # Campo para seleccionar área ejecutante (reemplaza responsable)
    AREA_EJECUTANTE_CHOICES = [
        ('', '-- Seleccionar área --'),
        ('Taller Mecánico', 'Taller Mecánico'),
        ('Mantenimiento', 'Mantenimiento'),
        ('Electricidad', 'Electricidad'),
        ('Instrumentación', 'Instrumentación'),
        ('Plomería', 'Plomería'),
        ('Pintura', 'Pintura'),
        ('Soldadura', 'Soldadura'),
        ('Carpintería', 'Carpintería'),
        ('Limpieza', 'Limpieza'),
        ('Seguridad', 'Seguridad'),
        ('Producción', 'Producción'),
        ('Calidad', 'Calidad'),
        ('Otro', 'Otro'),
    ]
    
    area_ejecutante = forms.ChoiceField(
        choices=AREA_EJECUTANTE_CHOICES,
        required=False,
        label='Área Ejecutante',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    # Campo para seleccionar múltiples áreas ejecutantes
    areas_ejecutantes = forms.MultipleChoiceField(
        choices=[
            ('Taller Mecánico', 'Taller Mecánico'),
            ('Mantenimiento', 'Mantenimiento'),
            ('Electricidad', 'Electricidad'),
            ('Instrumentación', 'Instrumentación'),
            ('Plomería', 'Plomería'),
            ('Pintura', 'Pintura'),
            ('Soldadura', 'Soldadura'),
            ('Carpintería', 'Carpintería'),
            ('Limpieza', 'Limpieza'),
            ('Seguridad', 'Seguridad'),
            ('Producción', 'Producción'),
            ('Calidad', 'Calidad'),
            ('Otro', 'Otro'),
        ],
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={
            'class': 'area-checkbox',
        }),
        label='Áreas Ejecutantes'
    )
    
    class Meta:
        model = OrdenTrabajo
        exclude = ['creado_por', 'modificado_por', 'creado', 'modificado', 'horas_utilizadas', 'temporizador_estado', 'temporizador_inicio', 'temporizador_acumulado', 'folio', 'horas_programadas']
        widgets = {
            'fecha_inicio': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'fecha_limite': forms.DateTimeInput(attrs={
                'type': 'datetime-local',
                'class': 'form-control'
            }),
            'descripcion': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-control',
                'placeholder': 'Describa el trabajo a realizar...'
            }),
            'descripcion_trabajo': forms.Textarea(attrs={
                'rows': 4,
                'class': 'form-control',
                'placeholder': 'Describa el trabajo realizado...'
            }),
            'notas': forms.Textarea(attrs={
                'rows': 3,
                'class': 'form-control',
                'placeholder': 'Notas adicionales...'
            }),
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Título de la orden de trabajo'
            }),
            'empresa': forms.Select(attrs={'class': 'form-control'}),
            'area_solicitante': forms.Select(attrs={'class': 'form-control'}),
            'prioridad': forms.Select(attrs={'class': 'form-control'}),
            'estado': forms.Select(attrs={'class': 'form-control'}),
            'tipo_trabajo': forms.Select(attrs={'class': 'form-control'}),
            'responsable': forms.Select(attrs={'class': 'form-control'}),
            'supervisor': forms.Select(attrs={'class': 'form-control'}),
            'equipo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Equipo asociado al trabajo'
            }),
            # area_ejecutante is now handled by the ChoiceField above
            'horas_utilizadas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'step': '0.01',
                'placeholder': '0.00'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Filtrar usuarios activos para el campo responsable
        self.fields['responsable'].queryset = User.objects.filter(is_active=True).order_by('username')
        self.fields['responsable'].empty_label = "-- Seleccionar técnico (opcional) --"
        self.fields['responsable'].label = 'Técnico Asignado'
        self.fields['responsable'].required = False
        
        # Establecer campos como no requeridos (se manejan internamente)
        self.fields['estado_firma_tecnico'].required = False
        self.fields['estado_firma_supervisor'].required = False
        self.fields['estado_firma_usuario'].required = False
        self.fields['estado_firma_area_ejecutante'].required = False
        self.fields['estado_revision'].required = False
        
        # Cargar áreas ejecutantes existentes si es edición
        if self.instance.pk:
            areas_existentes = AreaInvolucrada.objects.filter(orden_trabajo=self.instance).values_list('area', flat=True)
            self.initial['areas_ejecutantes'] = list(areas_existentes)
    
    def save(self, commit=True):
        orden = super().save(commit=False)
        
        if commit:
            orden.save()
            
            # Guardar áreas ejecutantes
            if 'areas_ejecutantes' in self.cleaned_data:
                areas = self.cleaned_data['areas_ejecutantes']
                
                # Eliminar áreas existentes
                AreaInvolucrada.objects.filter(orden_trabajo=orden).delete()
                
                # Crear nuevas áreas
                for area in areas:
                    AreaInvolucrada.objects.create(orden_trabajo=orden, area=area)
        
        return orden


class RepuestoForm(forms.ModelForm):
    """Formulario para agregar repuestos a una orden de trabajo"""
    
    class Meta:
        model = Repuesto
        fields = ['descripcion', 'cantidad', 'costo_unitario']
        widgets = {
            'descripcion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre del repuesto'
            }),
            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '1',
                'value': '1'
            }),
            'costo_unitario': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'step': '0.01',
                'placeholder': '0.00'
            }),
        }


class AdjuntoOrdenForm(forms.ModelForm):
    """Formulario para subir archivos adjuntos"""
    
    class Meta:
        model = AdjuntoOrden
        fields = ['archivo', 'descripcion']
        widgets = {
            'archivo': forms.FileInput(attrs={
                'class': 'form-control-file',
                'accept': '.pdf,.jpg,.jpeg,.png,.doc,.docx,.xls,.xlsx'
            }),
            'descripcion': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Descripción del archivo (opcional)'
            }),
        }


class EstadoChangeForm(forms.Form):
    """Formulario para cambiar el estado de una orden de trabajo"""
    
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('en_proceso', 'En Proceso'),
        ('completada', 'Completada'),
        ('cancelada', 'Cancelada'),
    ]
    
    nuevo_estado = forms.ChoiceField(
        choices=ESTADO_CHOICES,
        label='Nuevo Estado',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    notas = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 3,
            'class': 'form-control',
            'placeholder': 'Notas sobre el cambio de estado (opcional)'
        }),
        required=False,
        label='Notas'
    )


class RevisionForm(forms.Form):
    """Formulario para que el supervisor revise y apruebe/redirija/cancele la ODT"""
    
    ACCION_CHOICES = [
        ('aprobada', 'Aprobar ODT'),
        ('redirigida', 'Redirigir a otra área'),
        ('cancelada', 'Cancelar ODT'),
    ]
    
    AREA_CHOICES = [
        ('', '-- Seleccionar área --'),
        ('Mantenimiento', 'Mantenimiento'),
        ('Producción', 'Producción'),
        ('Calidad', 'Calidad'),
        ('Almacén', 'Almacén'),
        ('Administración', 'Administración'),
        ('Recursos Humanos', 'Recursos Humanos'),
        ('TI', 'TI'),
        ('Compras', 'Compras'),
        ('Ingeniería', 'Ingeniería'),
        ('Seguridad', 'Seguridad'),
    ]
    
    accion = forms.ChoiceField(
        choices=ACCION_CHOICES,
        label='Acción',
        widget=forms.Select(attrs={
            'class': 'form-control',
            'onchange': 'toggleAreaField(this.value)'
        })
    )
    
    area_redirigida = forms.ChoiceField(
        choices=AREA_CHOICES,
        label='Área a Redirigir',
        required=False,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    motivo = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 4,
            'class': 'form-control',
            'placeholder': 'Motivo de la redirección o cancelación'
        }),
        required=True,
        label='Motivo'
    )


class ActividadAreaForm(forms.ModelForm):
    """Formulario para que cada técnico registre lo que realizó en un área específica"""

    class Meta:
        model = ActividadArea
        fields = ['area_ejecutante', 'descripcion_trabajo', 'horas_trabajadas']
        widgets = {
            'area_ejecutante': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Área ejecutante'
            }),
            'descripcion_trabajo': forms.Textarea(attrs={
                'rows': 3,
                'class': 'form-control',
                'placeholder': 'Describa el trabajo realizado en esta área...'
            }),
            'horas_trabajadas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'step': '0.01',
                'placeholder': '0.00'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields['area_ejecutante'].disabled = True


class HorasProgramadasForm(forms.ModelForm):
    """Formulario exclusivo para técnicos para actualizar horas programadas"""

    class Meta:
        model = OrdenTrabajo
        fields = ['horas_programadas']
        widgets = {
            'horas_programadas': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '0',
                'step': '0.01',
                'placeholder': '0.00'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

