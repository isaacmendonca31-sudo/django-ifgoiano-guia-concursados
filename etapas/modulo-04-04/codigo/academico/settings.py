"""Só o pedaço com os dois apps do sistema em INSTALLED_APPS."""

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "edu",    # cursos e matrículas
    "comum",  # aluno, cadastro e login
]
