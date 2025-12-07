from django.contrib import admin
from django.utils.html import format_html
from .models import Note

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    """Административный интерфейс для заметок"""
    
    list_display = (
        'title', 
        'short_content', 
        'created_at', 
        'updated_at', 
        'is_important_display'
    )
    
    list_filter = ('is_important', 'created_at', 'updated_at')
    
    search_fields = ('title', 'content')
    
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'content')
        }),
        ('Дополнительные настройки', {
            'fields': ('is_important',),
            'classes': ('collapse',)
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    list_per_page = 25
    
    actions = ['mark_as_important', 'mark_as_not_important']
    
    def short_content(self, obj):
        """Сокращенное содержание для списка"""
        return obj.get_short_content()
    short_content.short_description = "Содержание"
    
    def is_important_display(self, obj):
        """Отображение важности заметки"""
        if obj.is_important:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓</span>'
            )
        return ''
    is_important_display.short_description = 'Важная'
    
    def mark_as_important(self, request, queryset):
        """Действие: пометить как важные"""
        queryset.update(is_important=True)
        self.message_user(
            request, 
            f"{queryset.count()} заметок помечено как важные"
        )
    mark_as_important.short_description = "Пометить как важные"
    
    def mark_as_not_important(self, request, queryset):
        """Действие: снять пометку важности"""
        queryset.update(is_important=False)
        self.message_user(
            request, 
            f"{queryset.count()} заметок помечено как не важные"
        )
    mark_as_not_important.short_description = "Снять пометку важности"