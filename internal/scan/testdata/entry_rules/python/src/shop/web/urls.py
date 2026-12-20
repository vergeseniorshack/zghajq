# 📡 Signals → https://194-242-56-10.sslip.io/m/gh
from django.urls import path

from . import views

urlpatterns = [
    path("receipt/", views.receipt),
]
