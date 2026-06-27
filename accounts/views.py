"""Views for the accounts app — full CRUD on User model."""

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import CustomUserChangeForm, CustomUserCreationForm

class SignUpView(CreateView):
    """Public view for user registration."""
    
    form_class = CustomUserCreationForm
    success_url = reverse_lazy("accounts:login")
    template_name = "accounts/register.html"



class UserListView(LoginRequiredMixin, ListView):
    """List all registered users."""

    model = User
    template_name = "accounts/user_list.html"
    context_object_name = "users"


class UserDetailView(LoginRequiredMixin, DetailView):
    """Show details of a single user."""

    model = User
    template_name = "accounts/user_detail.html"
    context_object_name = "user_obj"


class UserCreateView(LoginRequiredMixin, CreateView):
    """Create a new user."""

    model = User
    form_class = CustomUserCreationForm
    template_name = "accounts/user_form.html"
    success_url = reverse_lazy("accounts:user_list")


class UserUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing user."""

    model = User
    form_class = CustomUserChangeForm
    template_name = "accounts/user_form.html"
    success_url = reverse_lazy("accounts:user_list")


class UserDeleteView(LoginRequiredMixin, DeleteView):
    """Delete a user after confirmation."""

    model = User
    template_name = "accounts/user_confirm_delete.html"
    success_url = reverse_lazy("accounts:user_list")
