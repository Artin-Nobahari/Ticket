from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'common/home.html')


def about_us(request):
    return render(request, 'common/about-us.html')


def contact_us(request):
    return render(request, 'common/contact-us.html')