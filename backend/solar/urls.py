from django.urls import path
from . import views
from django.http import JsonResponse
from config.paths import *
from services.handlers.data_handler import process_inputs

urlpatterns = [
    path("test/", views.test),
    path("query/", views.query),
]