"""Views for the notes app — full CRUD on Note model."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import NoteForm
from .models import Note


class NoteListView(LoginRequiredMixin, ListView):
    """List all notes belonging to the current user."""

    model = Note
    template_name = "notes/note_list.html"
    context_object_name = "notes"

    def get_queryset(self):
        qs = Note.objects.filter(owner=self.request.user).select_related("pdf")
        pdf_id = self.request.GET.get("pdf")
        if pdf_id:
            qs = qs.filter(pdf_id=pdf_id)
        return qs


class NoteDetailView(LoginRequiredMixin, DetailView):
    """Show a single note."""

    model = Note
    template_name = "notes/note_detail.html"
    context_object_name = "note"

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)


class NoteCreateView(LoginRequiredMixin, CreateView):
    """Create a new note, auto-assigning the owner."""

    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"
    success_url = reverse_lazy("notes:note_list")

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs

    def get_initial(self):
        initial = super().get_initial()
        pdf_id = self.request.GET.get("pdf")
        page = self.request.GET.get("page")
        if pdf_id:
            initial["pdf"] = pdf_id
        if page:
            initial["page"] = page
        return initial

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class NoteUpdateView(LoginRequiredMixin, UpdateView):
    """Edit an existing note."""

    model = Note
    form_class = NoteForm
    template_name = "notes/note_form.html"
    success_url = reverse_lazy("notes:note_list")

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs["user"] = self.request.user
        return kwargs


class NoteDeleteView(LoginRequiredMixin, DeleteView):
    """Delete a note after confirmation."""

    model = Note
    template_name = "notes/note_confirm_delete.html"
    success_url = reverse_lazy("notes:note_list")

    def get_queryset(self):
        return Note.objects.filter(owner=self.request.user)
