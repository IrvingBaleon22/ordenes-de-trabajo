from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Articulo
from .forms import ArticuloForm

@login_required
def articulo_list(request):
    articulos = Articulo.objects.all()
    query = request.GET.get('q')
    if query:
        articulos = articulos.filter(
            Q(articulo_microsip__icontains=query) |
            Q(linea__icontains=query) |
            Q(articulo__icontains=query)
        )
    return render(request, 'articulos/articulo_list.html', {'articulos': articulos, 'query': query})

@login_required
def articulo_create(request):
    if request.method == 'POST':
        form = ArticuloForm(request.POST)
        if form.is_valid():
            articulo = form.save()
            messages.success(request, f'Artículo "{articulo.articulo}" creado exitosamente.')
            return redirect('articulo_list')
    else:
        form = ArticuloForm()
    return render(request, 'articulos/articulo_create.html', {'form': form})

@login_required
def articulo_edit(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)
    if request.method == 'POST':
        form = ArticuloForm(request.POST, instance=articulo)
        if form.is_valid():
            articulo = form.save()
            messages.success(request, f'Artículo "{articulo.articulo}" actualizado exitosamente.')
            return redirect('articulo_list')
    else:
        form = ArticuloForm(instance=articulo)
    return render(request, 'articulos/articulo_edit.html', {'form': form, 'articulo': articulo})

@login_required
def articulo_delete(request, pk):
    articulo = get_object_or_404(Articulo, pk=pk)
    if request.method == 'POST':
        nombre = articulo.articulo
        articulo.delete()
        messages.success(request, f'Artículo "{nombre}" eliminado exitosamente.')
        return redirect('articulo_list')
    return render(request, 'articulos/articulo_confirm_delete.html', {'articulo': articulo})
