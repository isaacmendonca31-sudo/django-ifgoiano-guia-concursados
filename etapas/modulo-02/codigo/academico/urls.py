"""Rotas principais: admin + rotas do app edu na raiz."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # include() delega o restante do caminho para o urls.py do app.
    path("", include("edu.urls")),
]
