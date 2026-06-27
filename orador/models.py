"""Models for the orador app."""

from django.conf import settings
from django.db import models


class Category(models.Model):
    """Categories for public PDF documents."""

    name = models.CharField("Nome", max_length=100, unique=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ["name"]

    def __str__(self):
        return self.name


class PDFDocument(models.Model):
    """Stores a user-uploaded PDF for text-to-speech reading."""

    title = models.CharField("Título", max_length=255)
    file = models.FileField("Arquivo PDF", upload_to="pdfs/")
    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Enviado por",
    )
    is_favorite = models.BooleanField("Favorito", default=False)
    is_public = models.BooleanField("Público", default=False)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        verbose_name="Categoria",
    )
    uploaded_at = models.DateTimeField("Enviado em", auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]
        verbose_name = "Documento PDF"
        verbose_name_plural = "Documentos PDF"

    def __str__(self):
        return self.title

