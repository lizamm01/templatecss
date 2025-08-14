from django.urls import path,include
from configapp.views import *


urlpatterns = [
    path('',index, name='home'),
    path('category.html/',category, name='home'),
    path('contact.html/',contact, name='home'),
    path('listing.html/',listing, name='home')
]