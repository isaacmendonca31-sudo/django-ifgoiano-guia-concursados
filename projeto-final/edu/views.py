"""
Views públicas e de matrícula.

Vale para o arquivo todo: só ler é GET (home, busca, detalhe);
mudar alguma coisa é POST com CSRF (matricular, desmatricular).
Se desmatricular fosse um link GET, só visitar a URL já apagaria
o registro — até uma pré-busca do navegador faria isso.
"""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from comum.views import obter_aluno

from .forms import MatriculaForm
from .models import Curso, Matricula

CURSOS_POR_PAGINA = 3


def _cursos_ativos():
    # Ordenar antes de paginar: sem order_by, a ordem entre páginas
    # não é garantida e um curso pode repetir ou sumir ao paginar.
    return Curso.objects.filter(ativo=True).order_by('codigo')


def home(request):
    paginator = Paginator(_cursos_ativos(), CURSOS_POR_PAGINA)
    # get_page trata página inválida/fora do intervalo sem dar erro.
    cursos = paginator.get_page(request.GET.get('page'))
    return render(request, 'edu/home.html', {'cursos': cursos})


def buscar(request):
    """Busca por GET: o termo vai na URL e o resultado pode ser
    salvo/compartilhado, diferente de um POST."""
    termo = (request.GET.get('busca') or '').strip()
    cursos = _cursos_ativos()
    if termo:
        # icontains = contém, sem diferenciar maiúscula/minúscula.
        # Q(...) | Q(...) é o "ou" entre descrição e código.
        cursos = cursos.filter(
            Q(descricao__icontains=termo) | Q(codigo__icontains=termo)
        )
    paginator = Paginator(cursos, CURSOS_POR_PAGINA)
    pagina = paginator.get_page(request.GET.get('page'))
    return render(
        request,
        'edu/buscar.html',
        {'cursos': pagina, 'termo_busca': termo},
    )


def curso_detalhe(request, curso_id):
    # Curso inativo não é público: 404, como se não existisse.
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    aluno = obter_aluno(request.user)
    matricula = None
    if aluno is not None:
        matricula = (
            aluno.matriculas.filter(curso=curso).first()
        )

    # Situação da pessoa em relação ao curso, com nomes claros em
    # vez de números mágicos (0, 1, 2, 3): o template decide o que
    # mostrar a partir daqui, sem regra escondida no HTML.
    if not request.user.is_authenticated:
        situacao = 'nao_logado'
    elif aluno is None:
        situacao = 'logado_nao_aluno'
    elif matricula is not None:
        situacao = 'ja_matriculado'
    else:
        situacao = 'pode_matricular'

    return render(
        request,
        'edu/curso_detail.html',
        {
            'curso': curso,
            'situacao': situacao,
            'pode_matricular': situacao == 'pode_matricular',
            'ja_matriculado': situacao == 'ja_matriculado',
            'matricula': matricula,
        },
    )


def gerar_numero_matricula(aluno, curso, tentativa=1):
    """Número legível: ano + id do aluno + id do curso, com zeros.

    Ex.: 20260000700012. Como aluno+curso é único, o número base já
    nasce único; o sufixo de tentativa só entra se algum registro
    manual tiver ocupado esse número antes.
    """
    base = f'{timezone.now().year}{aluno.pk:05d}{curso.pk:05d}'
    if tentativa == 1:
        return base
    return f'{base}-{tentativa}'


@login_required
def matricular(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    aluno = obter_aluno(request.user)

    if aluno is None:
        messages.error(
            request,
            'Sua conta não tem perfil de aluno, então não é '
            'possível se matricular.',
        )
        return redirect('curso_detalhe', curso_id=curso.pk)

    if aluno.matriculas.filter(curso=curso).exists():
        messages.warning(request, 'Você já está matriculado neste curso.')
        return redirect('curso_detalhe', curso_id=curso.pk)

    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            observacao = form.cleaned_data['observacao'].strip()
            # Tenta gravar; se o número colidir com um registro
            # existente, gera o próximo sufixo e tenta de novo.
            # Se a colisão for aluno+curso (reenvio simultâneo),
            # avisa em vez de duplicar.
            for tentativa in range(1, 11):
                try:
                    with transaction.atomic():
                        matricula = Matricula.objects.create(
                            aluno=aluno,
                            curso=curso,
                            matricula=gerar_numero_matricula(
                                aluno, curso, tentativa
                            ),
                            observacao=observacao,
                        )
                except IntegrityError:
                    if aluno.matriculas.filter(curso=curso).exists():
                        messages.warning(
                            request,
                            'Você já está matriculado neste curso.',
                        )
                        return redirect(
                            'curso_detalhe', curso_id=curso.pk
                        )
                    continue
                messages.success(
                    request,
                    f'Matrícula {matricula.matricula} realizada '
                    f'em {curso.descricao}.',
                )
                return redirect('dashboard')
            messages.error(
                request,
                'Não foi possível gerar o número de matrícula. '
                'Tente novamente.',
            )
            return redirect('curso_detalhe', curso_id=curso.pk)
    else:
        form = MatriculaForm()

    return render(
        request,
        'edu/matricular.html',
        {'curso': curso, 'form': form},
    )


@login_required
@require_POST
def desmatricular(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id)
    aluno = obter_aluno(request.user)
    if aluno is None:
        messages.error(request, 'Sua conta não tem perfil de aluno.')
        return redirect('curso_detalhe', curso_id=curso.pk)

    # Só apaga matrícula do próprio aluno: filtrar por aluno aqui é
    # o que impede desmatricular outra pessoa mexendo na URL.
    apagadas, _ = aluno.matriculas.filter(curso=curso).delete()
    if apagadas:
        messages.success(
            request, f'Matrícula cancelada em {curso.descricao}.'
        )
        return redirect('dashboard')
    messages.error(request, 'Você não está matriculado neste curso.')
    return redirect('curso_detalhe', curso_id=curso.pk)
