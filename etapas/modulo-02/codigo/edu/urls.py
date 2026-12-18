"""Rotas do app edu.

A rota vazia ('') é a raiz do site. Com name='home', dá para
chamar esta rota pelo nome nos templates ({% url 'home' %}),
sem precisar decorar a URL.
"""

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
]
