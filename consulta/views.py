from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Consulta, Comment, PurchaseItem, DocumentAttachment, StatusChangeHistory
from .forms import ConsultaForm, CommentForm, PurchaseItemForm, DocumentAttachmentForm, StatusChangeForm
import openpyxl
from datetime import datetime

@login_required
def consulta_list(request):
    consultas = Consulta.objects.all()
    return render(request, 'consulta/consulta_list.html', {'consultas': consultas})

def consulta_detail(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    comments = consulta.comments.all()
    purchase_items = consulta.purchase_items.all()
    attachments = consulta.attachments.all()
    comment_form = CommentForm()
    purchase_item_form = PurchaseItemForm()
    attachment_form = DocumentAttachmentForm()
    return render(request, 'consulta/consulta_detail.html', {
        'consulta': consulta,
        'comments': comments,
        'purchase_items': purchase_items,
        'attachments': attachments,
        'comment_form': comment_form,
        'purchase_item_form': purchase_item_form,
        'attachment_form': attachment_form,
    })

@login_required
def consulta_create(request):
    if request.method == 'POST':
        form = ConsultaForm(request.POST, request.FILES)
        if form.is_valid():
            consulta = form.save(commit=False)
            consulta.creado_por = request.user.username
            consulta.recibida_por = request.user.username  # Set who received it

            if 'excel_file' in request.FILES:
                excel_file = request.FILES['excel_file']
                wb = openpyxl.load_workbook(excel_file)
                ws = wb.active
                # Assuming the Excel has data in specific cells, adjust as needed
                consulta.title = ws['A1'].value or consulta.title
                consulta.empresa = ws['B1'].value or consulta.empresa
                # Add more fields as per Excel structure
            consulta.save()
            return redirect('consulta_detail', pk=consulta.pk)
    else:
        form = ConsultaForm()
    return render(request, 'consulta/consulta_create.html', {'form': form})



@login_required
def add_comment(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.consulta = consulta
            comment.user = request.user
            comment.save()
            messages.success(request, 'Comentario agregado exitosamente.')
        return redirect('consulta_detail', pk=pk)
    return redirect('consulta_detail', pk=pk)

@login_required
def add_purchase_item(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        form = PurchaseItemForm(request.POST)
        if form.is_valid():
            purchase_item = form.save(commit=False)
            purchase_item.consulta = consulta
            purchase_item.save()
            messages.success(request, 'Partida de compra agregada exitosamente.')
        return redirect('consulta_detail', pk=pk)
    return redirect('consulta_detail', pk=pk)

@login_required
def add_attachment(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        form = DocumentAttachmentForm(request.POST, request.FILES)
        if form.is_valid():
            attachment = form.save(commit=False)
            attachment.consulta = consulta
            attachment.uploaded_by = request.user
            attachment.save()
            messages.success(request, 'Documento adjunto agregado exitosamente.')
        return redirect('consulta_detail', pk=pk)
    return redirect('consulta_detail', pk=pk)

@login_required
def consulta_edit(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        form = ConsultaForm(request.POST, request.FILES, instance=consulta)
        if form.is_valid():
            consulta = form.save(commit=False)
            consulta.modificado_por = request.user.username
            consulta.save()
            messages.success(request, f'Consulta "{consulta.title}" actualizada exitosamente.')
            return redirect('consulta_detail', pk=consulta.pk)
    else:
        form = ConsultaForm(instance=consulta)
    return render(request, 'consulta/consulta_edit.html', {'form': form, 'consulta': consulta})

@login_required
def consulta_delete(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        title = consulta.title
        consulta.delete()
        messages.success(request, f'Consulta "{title}" eliminada exitosamente.')
        return redirect('consulta_list')
    return render(request, 'consulta/consulta_confirm_delete.html', {'consulta': consulta})

@login_required
def consulta_update_status(request, pk):
    consulta = get_object_or_404(Consulta, pk=pk)
    if request.method == 'POST':
        form = StatusChangeForm(request.POST)
        if form.is_valid():
            old_status = consulta.estado
            new_status = form.cleaned_data['new_status']
            notes = form.cleaned_data['notes']

            # Create status change history
            StatusChangeHistory.objects.create(
                consulta=consulta,
                old_status=old_status,
                new_status=new_status,
                changed_by=request.user,
                notes=notes
            )

            # Update consulta status
            consulta.estado = new_status
            consulta.modificado_por = request.user.username
            consulta.save()

            messages.success(request, f'Estado de la consulta "{consulta.title}" actualizado a "{new_status}".')
        return redirect('consulta_detail', pk=pk)
    else:
        form = StatusChangeForm()
    return render(request, 'consulta/consulta_update_status.html', {'form': form, 'consulta': consulta})

@login_required
def consulta_tracking(request):
    # Get all consultas with their status history
    consultas = Consulta.objects.all().prefetch_related('status_history')
    status_history = StatusChangeHistory.objects.all().select_related('consulta', 'changed_by').order_by('-changed_at')

    return render(request, 'consulta/consulta_tracking.html', {
        'consultas': consultas,
        'status_history': status_history,
    })
