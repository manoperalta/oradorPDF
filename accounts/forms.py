"""Forms for the accounts app."""

from django import forms
from django.contrib.auth.forms import UserChangeForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Profile


class CustomUserCreationForm(UserCreationForm):
    """Form for creating new users with essential fields."""

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email")


class CustomUserChangeForm(UserChangeForm):
    """Form for updating users without requiring password change."""

    password = None
    is_private = forms.BooleanField(
        label="Perfil Privado",
        required=False,
        help_text="Se ativado, seus PDFs públicos não serão listados na Biblioteca compartilhada.",
        widget=forms.CheckboxInput(attrs={"class": "form-check-input"}),
    )

    class Meta:
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "is_active",
            "is_staff",
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            profile, _ = Profile.objects.get_or_create(user=self.instance)
            self.fields["is_private"].initial = profile.is_private

    def save(self, commit=True):
        user = super().save(commit=commit)
        profile, _ = Profile.objects.get_or_create(user=user)
        profile.is_private = self.cleaned_data.get("is_private", False)
        profile.save()
        return user

