from django.urls import path
from .views import *


app_name = 'common'

urlpatterns = [
    path('', home, name='home'),
    path('about-us/', about_us, name='about-us'),
    path('contact-us/', contact_us, name='contact-us'),
]
