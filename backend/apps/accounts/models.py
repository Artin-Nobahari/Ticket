from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

from .managers import *


class CustomUser(AbstractUser):
    """
    Custom User class.
    """

    email = models.EmailField(
        max_length=150,
        unique=True,
        verbose_name=_("email"),
        error_messages={
            "unique": _("A user with that email already exists."),
        },
    )

    phone_number = models.CharField(
        max_length=15,
        unique=True,
        verbose_name=_("Phone number"),
        error_messages={
            "unique": _("A user with that Phone number already exists."),
        },
    )

    full_name = models.CharField(
        max_length=255,
        blank=True,
        verbose_name=_("full name"),
    )

    GENDER = [
        ("male", _("male")),
        ("female", _("female")),
        ("other", _("other")),
    ]

    gender = models.CharField(
        choices=GENDER,
        max_length=10,
        blank=True,
        verbose_name=_("gender"),
    )

    birth_date = models.DateField(
        max_length=10,
        blank=True,
    )

    avatar = models.ImageField(
        upload_to="users/avatars/",
        blank=True,
        verbose_name="Profile image",
    )

    date_update = models.DateTimeField(
        auto_now=True,
        verbose_name=_("date update"),
    )

    REQUIRED_FIELDS = [
        "email",
        "phone",
    ]

    objects = CustomUserManager()

    class Meta:
        verbose_name = _("user")
        verbose_name_plural = _("users")

    def __str__(self):
        return self.username
