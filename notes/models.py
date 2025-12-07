from django.db import models
from django.utils import timezone
from django.urls import reverse

class Note(models.Model):
    """Модель для хранения заметок"""
    id = models.AutoField(primary_key=True)
    
    title = models.CharField(
        max_length=200,
        verbose_name="Заголовок",
        help_text="Введите заголовок заметки (максимум 200 символов)"
    )
    
    content = models.TextField(
        verbose_name="Содержание",
        help_text="Введите текст заметки"
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата обновления"
    )
    
    is_important = models.BooleanField(
        default=False,
        verbose_name="Важная заметка"
    )
    
    class Meta:
        verbose_name = "Заметка"
        verbose_name_plural = "Заметки"
        ordering = ['-updated_at']  # новые сверху
        indexes = [
            models.Index(fields=['-updated_at']),
            models.Index(fields=['is_important']),
        ]
    
    def __str__(self):
        """Строковое представление объекта"""
        return f"{self.title[:50]}..."
    
    def get_absolute_url(self):
        """URL для просмотра деталей заметки"""
        return reverse('note_detail', args=[str(self.id)])
    
    def get_short_content(self):
        """Сокращенное содержание (первые 100 символов)"""
        if len(self.content) > 100:
            return self.content[:100] + "..."
        return self.content
    
    def save(self, *args, **kwargs):
        """Переопределение сохранения для дополнительной логики"""
        if not self.title:
            self.title = f"Заметка от {timezone.now().strftime('%d.%m.%Y')}"
        super().save(*args, **kwargs)