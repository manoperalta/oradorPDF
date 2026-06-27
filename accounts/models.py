from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    """User profile extension containing privacy settings."""

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    is_private = models.BooleanField("Perfil Privado", default=False)

    def __str__(self):
        return f"Perfil de {self.user.username}"


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if not hasattr(instance, "profile"):
        Profile.objects.get_or_create(user=instance)
    instance.profile.save()

