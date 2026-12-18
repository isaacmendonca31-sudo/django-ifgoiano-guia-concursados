"""Só um pedaço do settings.py: o que esta etapa mexe.

Só as linhas que esta etapa mexe. O arquivo real é gerado pelo
startproject e tem bem mais coisa.
"""

# Idioma e fuso do Brasil: mensagens do Django e datas no padrão daqui.
LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Sao_Paulo"

USE_I18N = True
USE_TZ = True

# Banco padrão: SQLite, um arquivo local criado pelo migrate.
# Não precisa instalar nem iniciar servidor de banco nenhum.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "db.sqlite3",
    }
}
