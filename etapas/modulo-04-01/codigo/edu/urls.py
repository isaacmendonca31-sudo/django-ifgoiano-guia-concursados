"""Rotas nomeadas do app edu (home e cadastro)."""

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cadastro/", views.cadastro, name="cadastro"),
]
