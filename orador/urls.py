"""URL configuration for the orador app."""

from django.urls import path

from . import views

app_name = "orador"

urlpatterns = [
    path("", views.PDFListView.as_view(), name="pdf_list"),
    path("library/", views.LibraryView.as_view(), name="library"),
    path("favorites/", views.FavoritePDFListView.as_view(), name="pdf_favorites"),
    path("upload/", views.PDFCreateView.as_view(), name="pdf_upload"),
    path("<int:pk>/", views.PDFDetailView.as_view(), name="pdf_detail"),
    path("<int:pk>/delete/", views.PDFDeleteView.as_view(), name="pdf_delete"),
    path("<int:pk>/toggle-favorite/", views.ToggleFavoriteView.as_view(), name="toggle_favorite"),
    path("tts/", views.TTSView.as_view(), name="tts"),
]

