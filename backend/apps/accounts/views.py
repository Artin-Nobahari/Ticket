from django.shortcuts import render

# Create your views here.
def profile(request):
    """
        View user profile
    """

    contexts = {}

    return render(request, 'accounts/profile.html', context=contexts)
