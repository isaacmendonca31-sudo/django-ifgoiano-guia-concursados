"""Views do app edu nesta fase: só a home, ainda sem template."""

from django.http import HttpResponse


def home(request):
    """Responde um texto simples, só para provar que a rota funciona.

    No módulo 3 esta view passa a renderizar um template HTML.
    """
    return HttpResponse("Sistema de Matrículas — em construção")
