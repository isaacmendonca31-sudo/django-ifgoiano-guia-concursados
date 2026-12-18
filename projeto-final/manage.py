#!/usr/bin/env python
"""Ponto de entrada dos comandos do projeto (runserver, migrate, test...)."""
import os
import sys


def main():
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'academico.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            'Django não foi encontrado. Ative a .venv e instale '
            'as dependências com: pip install -r requirements.txt'
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
