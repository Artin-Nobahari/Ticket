from django.db import models

# Create your models here.
class BaseModel(models.Model):
    """"
        The BaseModel class creates `created_at` and `updated_at` fields for other model classes.
    """
    created_at = models.DateTimeField(
        auto_now_add=True,
        unique=False,
        blank=False,
        editable=False,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        unique=False,
        blank=False,
        editable=True,
    )

    class Meta:
        abstract = True


class SlugModel(models.Model):
    """
        The SlugModel class creates `slug` field for other model classes.
    """

    slug = models.SlugField(
        max_length=255,
        unique=True,
        blank=False,
        editable=True,
    )

    class Meta:
        abstract = True
