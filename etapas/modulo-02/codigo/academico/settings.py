"""Só o pedaço que registra o app edu em INSTALLED_APPS."""

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "edu",  # nosso app de matrículas (criado neste módulo)
]
