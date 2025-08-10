# feedback/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.feedback_form, name='feedback_form'),
    path('thank-you/', views.thank_you, name='thank_you'),
]
