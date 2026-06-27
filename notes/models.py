"""Models for the notes app — PDF annotations and notepad."""

from django.conf import settings
from django.db import models

from orador.models import PDFDocument


class Note(models.Model):
    """A note/annotation linked to a specific PDF and optionally to a page."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="Autor",
    )
    pdf = models.ForeignKey(
        PDFDocument,
        on_delete=models.CASCADE,
        related_name="notes",
        verbose_name="PDF",
    )
    page = models.PositiveIntegerField(
        "Página",
        null=True,
        blank=True,
        help_text="Número da página do PDF (opcional).",
    )
    title = models.CharField("Título", max_length=255)
    content = models.TextField("Conteúdo")
    created_at = models.DateTimeField("Criado em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizado em", auto_now=True)

    class Meta:
        ordering = ["-updated_at"]
        verbose_name = "Anotação"
        verbose_name_plural = "Anotações"

    def __str__(self):
        page_label = f" (p.{self.page})" if self.page else ""
        return f"{self.title}{page_label}"
