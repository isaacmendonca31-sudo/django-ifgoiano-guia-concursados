"""Uma view, dois momentos: GET mostra a página, POST recebe o envio."""

from django.shortcuts import render


def login(request):
    if request.method == "POST":
        # Os valores chegam pelos name= dos campos do formulário.
        email = request.POST.get("email", "").strip()
        senha = request.POST.get("senha", "")
        # A autenticação de verdade entra na parte 4.8.
        print(f"Tentativa de login: {email} (senha com {len(senha)} caracteres)")
    return render(request, "comum/login.html")
