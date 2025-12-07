from django import forms
from django.core.exceptions import ValidationError
from .models import Note

class NoteForm(forms.ModelForm):
    """Форма для создания и редактирования заметок"""
    
    class Meta:
        model = Note
        fields = ['title', 'content', 'is_important']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите заголовок...',
                'autofocus': True
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Введите текст заметки...',
                'rows': 10,
                'style': 'resize: vertical;'
            }),
            'is_important': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        labels = {
            'title': 'Заголовок',
            'content': 'Содержание',
            'is_important': 'Важная заметка',
        }
        help_texts = {
            'is_important': 'Отметьте, если заметка важная',
        }
    
    def clean_title(self):
        """Валидация заголовка"""
        title = self.cleaned_data.get('title')
        if not title:
            raise ValidationError("Заголовок не может быть пустым")
        title_str = str(title)
        if len(title_str) < 3:
            raise ValidationError("Заголовок должен содержать минимум 3 символа")
        return title_str
    
    def clean_content(self):
        """Валидация содержания"""
        content = self.cleaned_data.get('content')
        if content and len(content) > 10000:
            raise ValidationError("Слишком длинный текст (максимум 10000 символов)")
        return content