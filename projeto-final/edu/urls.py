"""Rotas do app edu (incluídas na raiz do projeto)."""

from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('buscar/', views.buscar, name='buscar'),
    path('cursos/<int:curso_id>/', views.curso_detalhe, name='curso_detalhe'),
    path(
        'cursos/<int:curso_id>/matricular/',
        views.matricular,
        name='matricular',
    ),
    path(
        'cursos/<int:curso_id>/desmatricular/',
        views.desmatricular,
        name='desmatricular',
    ),
]
