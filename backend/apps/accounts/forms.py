from django import forms
from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
)
from django.utils.translation import gettext_lazy as _

from .models import CustomUser

CSS_CLASSES = "w-full rounded-full border border-theme-700 bg-theme-800 px-4 py-3 outline-none transition focus:border-primary-500 focus:ring-4 focus:ring-primary-500 hover:border-primary-500 hover:scale-105 focus:scale-105 placeholder:first-letter:capitalize"


class SignUpForms(UserCreationForm):
    """
    Sign up form user.
    """

    class Meta:
        model = CustomUser

        fields = (
            "username",
            "email",
            "phone_number",
            "password1",
            "password2",
        )

        widgets = {
            "username": forms.TextInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter user name"),
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter your email"),
                }
            ),
            "phone_number": forms.NumberInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter your phone number"),
                }
            ),
            "password1": forms.PasswordInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter password"),
                }
            ),
            "password2": forms.PasswordInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter password confirmation"),
                }
            ),
        }


class SignInForms(AuthenticationForm):
    """
    Sign in form user.
    """

    class Meta:
        model = CustomUser

        fields = (
            "email",
            "password",
        )

        widgets = {
            "email": forms.EmailInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter your email"),
                }
            ),
            "password": forms.PasswordInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter your password"),
                }
            ),
        }


class ProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser

        fields = (
            "username",
            "email",
            "phone_number",
            "full_name",
            "gender",
            "birth_date",
            "avatar",
        )

        widgets = {
            "first_name": forms.TextInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter new first name"),
                }
            ),
            "last_name": forms.TextInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter new last name"),
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter new email"),
                }
            ),
            "phone": forms.TextInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter new phone"),
                }
            ),
            "avatar": forms.ClearableFileInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter new profile image"),
                }
            ),
        }
