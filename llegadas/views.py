from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Llegada
from .forms import LlegadaForm

@login_required
def llegada_list(request):
    llegadas = Llegada.objects.all()
    return render(request, 'llegadas/llegada_list.html', {'llegadas': llegadas})

@login_required
def llegada_create(request):
    if request.method == 'POST':
        form = LlegadaForm(request.POST)
        if form.is_valid():
            llegada = form.save()
            messages.success(request, f'Llegada "{llegada.articulos}" creada exitosamente.')
            return redirect('llegadas:llegada_list')
    else:
        form = LlegadaForm()
    return render(request, 'llegadas/llegada_create.html', {'form': form})

@login_required
def llegada_edit(request, pk):
    llegada = get_object_or_404(Llegada, pk=pk)
    if request.method == 'POST':
        form = LlegadaForm(request.POST, instance=llegada)
        if form.is_valid():
            llegada = form.save()
            messages.success(request, f'Llegada "{llegada.articulos}" actualizada exitosamente.')
            return redirect('llegadas:llegada_list')
    else:
        form = LlegadaForm(instance=llegada)
    return render(request, 'llegadas/llegada_edit.html', {'form': form, 'llegada': llegada})

@login_required
def llegada_delete(request, pk):
    llegada = get_object_or_404(Llegada, pk=pk)
    if request.method == 'POST':
        articulos = llegada.articulos
        llegada.delete()
        messages.success(request, f'Llegada "{articulos}" eliminada exitosamente.')
        return redirect('llegadas:llegada_list')
    return render(request, 'llegadas/llegada_confirm_delete.html', {'llegada': llegada})
