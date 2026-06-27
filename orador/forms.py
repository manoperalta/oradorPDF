"""Forms for the orador app."""

from django import forms

from .models import Category, PDFDocument


class PDFDocumentForm(forms.ModelForm):
    """Form for uploading a new PDF document with privacy and category."""

    is_public = forms.ChoiceField(
        label="Visibilidade",
        choices=[(False, "Privado (Apenas eu)"), (True, "Público (Biblioteca)")],
        widget=forms.Select(attrs={"class": "form-select", "id": "id_is_public"}),
        required=True,
    )

    category = forms.ModelChoiceField(
        queryset=Category.objects.all(),
        label="Categoria",
        empty_label="Selecione uma categoria...",
        required=False,
        widget=forms.Select(attrs={"class": "form-select", "id": "id_category"}),
    )

    class Meta:
        model = PDFDocument
        fields = ["title", "file", "is_public", "category"]
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex: Crime e Castigo",
            }),
            "file": forms.ClearableFileInput(attrs={
                "class": "form-control",
                "accept": "application/pdf",
            }),
        }

    def clean_is_public(self):
        val = self.cleaned_data.get("is_public")
        return str(val).lower() == 'true'

    def clean(self):
        cleaned_data = super().clean()
        is_public = cleaned_data.get("is_public")
        category = cleaned_data.get("category")

        if is_public and not category:
            self.add_error("category", "Selecione uma categoria para tornar o PDF público.")

        return cleaned_data

