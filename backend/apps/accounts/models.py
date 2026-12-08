from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

from .managers import *


class CustomUser(AbstractUser):
    username = None

    email = models.EmailField(unique=True, verbose_name=_("email"))

    phone = models.CharField(max_length=15, blank=True, verbose_name=_("Phone number"))

    profile_image = models.ImageField(
        upload_to="users/profiles/", blank=True, null=True, verbose_name="Profile image"
    )

    USERNAME_FIELD = "email"

    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    class Meta:
        verbose_name = _("User")
        verbose_name_plural = _("Users")

    def __str__(self):
        return self.email