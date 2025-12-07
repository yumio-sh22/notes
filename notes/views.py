from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
#from django.http import JsonResponse
#from django.views.decorators.http import require_POST
from django.contrib.auth.decorators import login_required
from .models import Note
from .forms import NoteForm

def note_list(request):
    """Список всех заметок"""
    notes = Note.objects.all().order_by('-updated_at')
    
    # Поиск по заметкам
    search_query = request.GET.get('search', '')
    if search_query:
        notes = notes.filter(title__icontains=search_query) | notes.filter(content__icontains=search_query)
        notes = notes.distinct()
        messages.info(request, f'Найдено заметок: {notes.count()}')
    
    # Фильтрация по важности
    important_only = request.GET.get('important', '')
    if important_only:
        notes = notes.filter(is_important=True)
    
    context = {
        'notes': notes,
        'search_query': search_query,
        'important_only': important_only,
        'total_notes': Note.objects.count(),
        'important_notes': Note.objects.filter(is_important=True).count(),
    }
    return render(request, 'notes/note_list.html', context)

def note_detail(request, pk):
    """Детальный просмотр заметки"""
    note = get_object_or_404(Note, pk=pk)
    return render(request, 'notes/note_detail.html', {'note': note})

def note_create(request):
    """Создание новой заметки"""
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save()
            messages.success(
                request, 
                f'Заметка "{note.title}" успешно создана!'
            )
            return redirect('note_detail', pk=note.pk)
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = NoteForm()
    
    return render(request, 'notes/note_form.html', {
        'form': form,
        'title': 'Создание новой заметки',
        'submit_text': 'Создать заметку'
    })

def note_update(request, pk):
    """Редактирование существующей заметки"""
    note = get_object_or_404(Note, pk=pk)
    
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            updated_note = form.save()
            messages.success(
                request, 
                f'Заметка "{updated_note.title}" успешно обновлена!'
            )
            return redirect('note_detail', pk=updated_note.pk)
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме')
    else:
        form = NoteForm(instance=note)
    
    return render(request, 'notes/note_form.html', {
        'form': form,
        'note': note,
        'title': f'Редактирование заметки: {note.title}',
        'submit_text': 'Сохранить изменения'
    })

def note_delete(request, pk):
    """Удаление заметки"""
    note = get_object_or_404(Note, pk=pk)
    
    if request.method == 'POST':
        note_title = note.title
        note.delete()
        messages.success(
            request, 
            f'Заметка "{note_title}" успешно удалена!'
        )
        return redirect('note_list')
    
    return render(request, 'notes/note_confirm_delete.html', {'note': note})

def toggle_importance(request, pk):
    """Переключение важности заметки (с перезагрузкой страницы)"""
    note = get_object_or_404(Note, pk=pk)
    note.is_important = not note.is_important
    note.save()
    messages.success(
        request, 
        f'Заметка "{note.title}" помечена как {"важная" if note.is_important else "обычная"}'
    )
    return redirect('note_list')