"""Rotas do projeto: cada app cuida das suas, aqui só incluímos."""

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    # edu fica na raiz: a home é '' e os cursos vivem em /cursos/...
    path('', include('edu.urls')),
    # comum fica sob /comum/: /comum/login/, /comum/cadastro/ etc.
    path('comum/', include('comum.urls')),
]

# Só em desenvolvimento o próprio Django serve a pasta de mídia
# (fotos e PPCs enviados). Em produção isso é trabalho do servidor
# web; o static() abaixo nem entra com DEBUG desligado.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
