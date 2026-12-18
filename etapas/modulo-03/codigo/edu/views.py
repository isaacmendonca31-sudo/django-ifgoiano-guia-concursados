"""View home renderizando template (sai o HttpResponse de texto)."""

from django.shortcuts import render


def home(request):
    """Mostra a página inicial a partir do template edu/home.html."""
    return render(request, "edu/home.html")
