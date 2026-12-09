from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .forms import (
    SignupForms,
    SigninForms,
    ProfileForm,
)

# Create your views here.
def signup(request):
    """
    View signup
    """

    if request.method == "POST":
        form = SignupForms(request.POST)

        if form.is_valid:
            user = form.save()
            login(request, user)

            next_url = request.POST.get("next")
            return redirect(next_url)

    else:
        form = SignupForms()

    contexts = {
        "form": form,
    }

    return render(request, "accounts/signup.html", context=contexts)


def signin(request):
    """
    View signin
    """
    
    if request.method == "POST":
        form = SigninForms(request, data=request.POST)

        if form.is_valid:
            user = form.get_user()
            login(request, user)

            next_url = request.POST.get("next")
            return redirect(next_url)

    else:
        form = SigninForms(request)

    contexts = {
        "form": form,
    }

    return render(request, "accounts/signin.html", context=contexts)


@login_required
@require_POST
def signout(request):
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
            next_url = request.POST.get("next")
            return redirect(next_url)

    else:
        form = ProfileForm(
            instance=redirect.user
        )

    contexts = {
        "form": form,
    }

    return render(request, "accounts/edit-profile.html", context=contexts)

