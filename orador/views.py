"""Views for the orador app — PDF CRUD and server-side TTS."""

import asyncio
import io
import logging

import edge_tts

from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView

from .forms import PDFDocumentForm
from .models import PDFDocument

logger = logging.getLogger(__name__)

# Vozes pt-BR disponíveis no edge-tts (Microsoft Edge TTS).
VOICES = {
    "male": "pt-BR-AntonioNeural",
    "female": "pt-BR-FranciscaNeural",
}


class PDFListView(LoginRequiredMixin, ListView):
    """List PDFs owned by the current user."""

    model = PDFDocument
    template_name = "orador/pdf_list.html"
    context_object_name = "pdfs"

    def get_queryset(self):
        return PDFDocument.objects.filter(uploaded_by=self.request.user)


class LibraryView(LoginRequiredMixin, ListView):
    """List all public PDFs from users with public profiles."""

    model = PDFDocument
    template_name = "orador/library.html"
    context_object_name = "pdfs"

    def get_queryset(self):
        return PDFDocument.objects.filter(
            is_public=True,
            uploaded_by__profile__is_private=False
        ).select_related('category', 'uploaded_by')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        from .models import Category
        context["categories"] = Category.objects.all()
        return context



class FavoritePDFListView(LoginRequiredMixin, ListView):
    """List favorite PDFs owned by the current user."""

    model = PDFDocument
    template_name = "orador/pdf_list.html"
    context_object_name = "pdfs"

    def get_queryset(self):
        return PDFDocument.objects.filter(uploaded_by=self.request.user, is_favorite=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["is_favorites_view"] = True
        return context


class ToggleFavoriteView(LoginRequiredMixin, View):
    """Toggle the favorite status of a PDF."""

    def post(self, request, pk, *args, **kwargs):
        pdf = get_object_or_404(PDFDocument, pk=pk, uploaded_by=request.user)
        pdf.is_favorite = not pdf.is_favorite
        pdf.save()
        return JsonResponse({"status": "success", "is_favorite": pdf.is_favorite})


class PDFCreateView(LoginRequiredMixin, CreateView):
    """Handle PDF upload, automatically assigning ownership."""

    model = PDFDocument
    form_class = PDFDocumentForm
    template_name = "orador/pdf_form.html"
    success_url = reverse_lazy("orador:pdf_list")

    def form_valid(self, form):
        form.instance.uploaded_by = self.request.user
        return super().form_valid(form)


class PDFDetailView(LoginRequiredMixin, DetailView):
    """Render a PDF page-by-page with embedded TTS player."""

    model = PDFDocument
    template_name = "orador/pdf_detail.html"
    context_object_name = "pdf"

    def get_queryset(self):
        from django.db.models import Q
        return PDFDocument.objects.filter(
            Q(uploaded_by=self.request.user) |
            Q(is_public=True, uploaded_by__profile__is_private=False)
        )



class PDFDeleteView(LoginRequiredMixin, DeleteView):
    """Delete a PDF after user confirmation."""

    model = PDFDocument
    template_name = "orador/pdf_confirm_delete.html"
    success_url = reverse_lazy("orador:pdf_list")

    def get_queryset(self):
        return PDFDocument.objects.filter(uploaded_by=self.request.user)


class TTSView(LoginRequiredMixin, View):
    """Generate MP3 audio from text using Microsoft Edge TTS (edge-tts).

    Accepts POST with ``text`` and ``voice`` (male|female) parameters and
    returns audio/mpeg.
    """

    def post(self, request, *args, **kwargs):
        text = request.POST.get("text", "").strip()
        if not text:
            return HttpResponse(status=400)

        voice_key = request.POST.get("voice", "male").strip().lower()
        voice = VOICES.get(voice_key, VOICES["male"])

        try:
            communicate = edge_tts.Communicate(text, voice)
            buffer = io.BytesIO()

            async def _run():
                async for chunk in communicate.stream():
                    if chunk["type"] == "audio":
                        buffer.write(chunk["data"])

            asyncio.run(_run())
            buffer.seek(0)
            return HttpResponse(
                buffer.read(), content_type="audio/mpeg"
            )
        except Exception:
            logger.exception("Erro ao gerar áudio TTS")
            return HttpResponse(
                "Falha na geração do áudio.", status=500
            )
