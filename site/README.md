# Mini site do guia

Este é o site de leitura do guia, publicado no GitHub Pages:

<https://isaacmendonca31-sudo.github.io/django-ifgoiano-guia-concursados/>

O visual segue o plano em `PLANO-DESIGN.md`: identidade profissional
pesquisável padrão GSOF, clareza acima de efeito.

Os textos ficam em capítulos Markdown dentro de `fonte/`. O HTML publicado
fica em `../docs/` e é gerado pelo script `gerar_site.py`, usando só a
biblioteca padrão do Python.

## Como regenerar

Na raiz do repositório:

```bash
python3 site/gerar_site.py
```

Depois confira o resultado abrindo `docs/index.html` ou servindo a pasta:

```bash
python3 -m http.server 8000 --directory docs
```

E abra <http://127.0.0.1:8000/>.

Não edite os HTML de `docs/` na mão: a próxima geração sobrescreve. Edite
os capítulos em `site/fonte/`, o CSS/JS em `site/fonte/assets/` ou o modelo
em `site/gerar_site.py`, gere de novo e publique a pasta `docs/` atualizada.
