from django.test import TestCase
from .models import Note

class NoteModelTest(TestCase):
    def test_note_creation(self):
        note = Note.objects.create(
            title="Тестовая заметка",
            content="Это тестовое содержание заметки"
        )
        self.assertEqual(note.title, "Тестовая заметка")
        self.assertEqual(note.content, "Это тестовое содержание заметки")
        self.assertFalse(note.is_important)