from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .forms import (
    SignUpForms,
    SignInForms,
    ProfileForm,
)

# Create your views here.
def sign_up(request):
    """
    View signup
    """

    if request.method == "POST":
        form = SignUpForms(request.POST)

        if form.is_valid:
            user = form.save()
            login(request, user)

            return redirect("common:home")

    else:
        form = SignUpForms()

    contexts = {
        "form": form,
    }

    return render(request, "accounts/sign-up.html", context=contexts)


def sign_in(request):
    """
    View signin
    """
    
    if request.method == "POST":
        form = SignInForms(request, data=request.POST)

        if form.is_valid:
            user = form.get_user()
            login(request, user)

            return redirect("common:home")

    else:
        form = SignInForms(request)

    contexts = {
        "form": form,
    }

    return render(request, "accounts/sign-in.html", context=contexts)


@login_required
@require_POST
def sign_out(request):
    """
    Run signout
    """

    logout(request)
    next_url = request.POST.get("next")
    return redirect


@login_required
def profile(request):
    """
    View user profile
    """

    return render(request, "accounts/profile.html")


@login_required
def edit_profile(request):
    """
    View signin
    """
    
    if request.method == "POST":
        form = ProfileForm(
            data=redirect.POST,
            files=redirect.FILES,
            instance=redirect.user,
        )

        if form.is_valid:
            form.save()
            return redirect("common:home")

    else:
        form = ProfileForm(
            instance=redirect.user
        )

    contexts = {
        "form": form,
    }

    return render(request, "accounts/edit-profile.html", context=contexts)

