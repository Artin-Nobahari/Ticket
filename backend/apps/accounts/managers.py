from django.db import models
from django.contrib.auth.models import UserManager


class CustomUserManager(UserManager):
    """
    Custom User Manager class.
    """
