"""View de cadastro exibindo e recebendo o CadastroForm."""

from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import CadastroForm


def cadastro(request):
    if request.method == "POST":
        form = CadastroForm(request.POST)
        if form.is_valid():
            # Salvar de verdade (User + Aluno) é a parte 4.11.
            messages.success(request, "Dados válidos! (salvar vem a seguir)")
            return redirect("login")
    else:
        form = CadastroForm()
    return render(request, "comum/cadastro.html", {"form": form})
