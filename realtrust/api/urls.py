# from django.conf.urls import urls
from django.urls import path
from .views import landing_page ,subscribe

urlpatterns = [
     path('', landing_page, name='home'),
     path('subscribe/', subscribe, name='subscribe'),
]