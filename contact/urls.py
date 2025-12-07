from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('services.html/', views.services, name='services.html'),
    path('track/', views.track, name='track'),
    path('contact/submit/', views.contact_form, name='contact_submit'),
]