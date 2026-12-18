"""Rotas principais do projeto nesta fase: só o admin.

As rotas do sistema (home, buscar, cadastro...) entram nos módulos
seguintes, conectando os urls.py de cada app aqui.
"""

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]
