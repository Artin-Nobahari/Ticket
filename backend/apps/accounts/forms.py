from django import forms
from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
)
from django.utils.translation import gettext_lazy as _

from .models import CustomUser


CSS_CLASSES = "w-full rounded-full border border-theme-700 bg-theme-800 px-4 py-3 outline-none transition focus:border-primary-500 focus:ring-4 focus:ring-primary-500 placeholder:first-letter:capitalize"


class SignupForms(UserCreationForm):
    """
    User signup form
    """

    first_name = forms.CharField(
        max_length=255,
        required=True,
        label=_("first name"),
    )

    last_name = forms.CharField(
        max_length=255,
        required=True,
        label=_("first name"),
    )

    email = forms.EmailField(
        required=True,
        label=_("email"),
    )

    phone_number = forms.CharField(
        max_length=15,
        required=True,
        label=_("phone number"),
    )

    class Meta:
        model = CustomUser

        fields = (
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "password1",
            "password2",
        )

    def clean_email(self):
        email = self.cleaned_data["email"].lower()

        if CustomUser.objects.filter(email=email).exists():
            raise forms.ValidationError(_("this email is already registered."))

        return email


class SigninForms(AuthenticationForm):
    username = forms.EmailField(
        required=True,
        label=("email"),
        widget=forms.EmailInput(
            attrs={"class": CSS_CLASSES, "placeholder": _("enter your email")}
        ),
    )

    password = forms.CharField(
        required=True,
        label=_("password"),
        widget=forms.PasswordInput(
            attrs={
                "class": CSS_CLASSES,
                "placeholder": _("enter your password"),
            }
        ),
    )


class ProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser

        fields = (
            "first_name",
            "last_name",
            "email",
            "phone",
            "profile_image",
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

            "profile_image": forms.ClearableFileInput(
                attrs={
                    "class": CSS_CLASSES,
                    "placeholder": _("enter new profile image"),
                }
            ),
        }
