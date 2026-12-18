"""Rotas: home, cadastro e detalhe por id."""

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("matricula/<int:matricula_id>/", views.matricula_detalhe,
         name="matricula_detalhe"),
]
