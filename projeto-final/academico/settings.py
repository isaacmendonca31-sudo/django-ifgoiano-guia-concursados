"""
Configurações do projeto Acadêmico (Django 5.2).

A ideia é rodar de cara para estudar (SQLite, DEBUG ligado), mas
sem criar hábito perigoso: segredo e DEBUG podem vir de variáveis
de ambiente, e os comentários mostram o que muda quando o sistema
vai para valer (produção).
"""

import os
from pathlib import Path

from django.contrib.messages import constants as message_constants

# BASE_DIR é a pasta do manage.py. Todos os caminhos abaixo partem
# daqui, então o projeto funciona em qualquer máquina/pasta.
BASE_DIR = Path(__file__).resolve().parent.parent

# Em produção, defina DJANGO_SECRET_KEY no ambiente e nunca versione
# o valor real. O padrão abaixo serve só para rodar localmente.
SECRET_KEY = os.environ.get(
    'DJANGO_SECRET_KEY',
    'django-insecure-apenas-para-estudo-local-troque-em-producao',
)

# DEBUG=True mostra páginas de erro detalhadas: ótimo estudando,
# vazamento de informação em produção. Lá, DJANGO_DEBUG=0.
DEBUG = os.environ.get('DJANGO_DEBUG', '1') == '1'

# Com DEBUG ligado o Django aceita localhost sozinho; em produção,
# liste os domínios reais em DJANGO_ALLOWED_HOSTS (separados por vírgula).
ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get('DJANGO_ALLOWED_HOSTS', '').split(',')
    if host.strip()
]

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # Apps do projeto: edu guarda cursos/matrículas e comum guarda
    # o aluno e as telas de conta (cadastro, login, dashboard).
    'edu',
    'comum',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    # CsrfViewMiddleware é quem recusa POST sem {% csrf_token %}.
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'academico.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        # Templates ficam numa pasta do projeto, compartilhada pelos
        # dois apps, em vez de espalhados dentro de cada app.
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'academico.wsgi.application'

# ---------------------------------------------------------------------
# Banco de dados: SQLite por padrão, PostgreSQL por variável de ambiente.
#
# Coisas que o pessoal costuma misturar:
# - SQL é a linguagem que o banco de dados entende (SELECT, INSERT...).
# - O Django, pelo ORM, gera esse SQL a partir dos models; no dia a
#   dia escrevemos Curso.objects.filter(...), não SQL na mão.
# - O banco (SQLite ou PostgreSQL) guarda os dados. Ele é outra coisa
#   que o servidor da aplicação.
# - `python manage.py runserver` sobe o servidor de DESENVOLVIMENTO do
#   Django em http://127.0.0.1:8000/ para testar no próprio computador.
#   Ele não é o banco e não serve para produção.
# - Em produção, nada de runserver: quem roda o Django é um servidor
#   de aplicação (ex.: Gunicorn/uWSGI), atrás de um servidor web
#   (ex.: Nginx/Apache), com DEBUG=False, ALLOWED_HOSTS preenchido,
#   `collectstatic` rodado para juntar os arquivos estáticos e a
#   pasta de mídia servida pelo servidor web.
#
# As variáveis de ambiente que este arquivo lê:
#   DB_ENGINE    sqlite (padrão) ou postgresql
#   DB_NAME      nome do banco (no SQLite, caminho do arquivo)
#   DB_USER      usuário do PostgreSQL
#   DB_PASSWORD  senha do PostgreSQL (vem do ambiente, nunca do código)
#   DB_HOST      endereço do servidor PostgreSQL (padrão: localhost)
#   DB_PORT      porta do PostgreSQL (padrão: 5432)
#
# Se você não definir nada disso, o projeto usa SQLite num arquivo
# local db.sqlite3. Não precisa de servidor de banco nenhum.
# ---------------------------------------------------------------------
DB_ENGINE = os.environ.get('DB_ENGINE', 'sqlite').strip().lower()

if DB_ENGINE == 'postgresql':
    # O driver é o psycopg, já declarado no requirements.txt.
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.postgresql',
            'NAME': os.environ.get('DB_NAME', 'db_academico'),
            'USER': os.environ.get('DB_USER', 'postgres'),
            'PASSWORD': os.environ.get('DB_PASSWORD', ''),
            'HOST': os.environ.get('DB_HOST', 'localhost'),
            'PORT': os.environ.get('DB_PORT', '5432'),
        }
    }
else:
    # Qualquer valor diferente de "postgresql" cai no SQLite local:
    # para estudo, funcionar de imediato vale mais que travar na subida.
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.environ.get('DB_NAME', BASE_DIR / 'db.sqlite3'),
        }
    }

# Regras de senha forte, checadas na hora do cadastro.
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Idioma e fuso do Brasil: datas no formato d/m/Y e horários locais.
LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Sao_Paulo'
USE_I18N = True
USE_TZ = True

# Arquivos estáticos são do projeto (CSS, avatar padrão) e vão para
# o Git. Mídia é arquivo enviado por usuário (foto, PPC): fica fora
# do Git e, em produção, quem serve é o servidor web, não o Django.
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
STATIC_ROOT = BASE_DIR / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Para onde o @login_required manda quem não está logado, e para
# onde ir depois de entrar/sair. São nomes de rota, não caminhos.
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'
LOGOUT_REDIRECT_URL = 'home'

# Cada nível de mensagem do Django vira uma classe no CSS
# (alert-success, alert-danger...). Os nomes seguem o padrão do
# Bootstrap, mesmo o CSS daqui sendo próprio, sem Bootstrap.
MESSAGE_TAGS = {
    message_constants.DEBUG: 'info',
    message_constants.INFO: 'info',
    message_constants.SUCCESS: 'success',
    message_constants.WARNING: 'warning',
    message_constants.ERROR: 'danger',
}
