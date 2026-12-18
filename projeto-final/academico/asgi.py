"""Entrada ASGI: o outro jeito de o servidor chamar o Django (assíncrono).

Veio pronta do startproject; neste projeto quem importa é o WSGI.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'academico.settings')

application = get_asgi_application()
