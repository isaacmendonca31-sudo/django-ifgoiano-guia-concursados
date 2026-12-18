"""Rotas do app comum (incluídas sob /comum/ no urls do projeto)."""

from django.urls import path

from . import views

urlpatterns = [
    path('cadastro/', views.cadastrar, name='cadastro'),
    path('login/', views.entrar, name='login'),
    path('logout/', views.sair, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
]
