"""Entrada WSGI: é por aqui que o servidor web chama o Django."""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'academico.settings')

application = get_wsgi_application()
