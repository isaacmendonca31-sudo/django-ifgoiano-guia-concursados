"""Registro do model no Admin (interface pronta do Django)."""

from django.contrib import admin

from .models import Matricula

admin.site.register(Matricula)
