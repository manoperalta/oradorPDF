"""Forms for the notes app."""

from django import forms

from .models import Note


class NoteForm(forms.ModelForm):
    """Form for creating and editing notes."""

    class Meta:
        model = Note
        fields = ["pdf", "page", "title", "content"]
        widgets = {
            "pdf": forms.Select(attrs={"class": "form-select"}),
            "page": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: 42",
                "min": 1,
            }),
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Título da anotação",
            }),
            "content": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 6,
                "placeholder": "Cole ou digite o trecho aqui…",
            }),
        }

    def __init__(self, *args, user=None, **kwargs):
        """Filter the PDF queryset to only show PDFs owned by the user."""
        super().__init__(*args, **kwargs)
        if user:
            self.fields["pdf"].queryset = (
                self.fields["pdf"].queryset.filter(uploaded_by=user)
            )
