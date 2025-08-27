from django.db import models

from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

from .specialization import Specialization


class UserRoles(models.TextChoices):
    CLIENT = "client", _("Client")
    WORKER = "worker", _("Worker")
    ADMIN = "admin", _("Admin")


class UserGender(models.TextChoices):
    MALE = "male", _("Male")
    FEMALE = "female", _("Female")
    OTHER = "other", _("Other")


class User(AbstractUser):
    role = models.CharField(max_length=10, choices=UserRoles.choices, default="client", verbose_name=_("Role"))

    gender = models.CharField(max_length=10, choices=UserGender.choices, blank=True, null=True, verbose_name=_("Gender"), help_text=_("Required for workers only"))
    specializations = models.ManyToManyField(Specialization, blank=True, related_name="workers")

    class Meta:
        verbose_name = _("User")
        verbose_name_plural = _("Users")

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
