from django.urls import path
from api import views

urlpatterns = [
    path("", views.beranda),
    path("api/", views.beranda),
    path("api/<str:nama>/", views.daftar),
    path("api/<str:nama>/<int:pk>/", views.detail),
]
