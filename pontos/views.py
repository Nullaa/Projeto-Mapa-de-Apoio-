from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import PontoDeApoioForm
from .models import PontoDeApoio
import json

def mapa(request):
    return render(request, 'pontos/mapa.html')

def lista(request):
    categoria = request.GET.get('categoria')
    pontos = PontoDeApoio.objects.filter(aprovado=True)
    if categoria:
        pontos = pontos.filter(categoria=categoria)
    return render(request, 'pontos/lista.html', {'pontos': pontos})

def cadastrar(request):
    form = PontoDeApoioForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        ponto = form.save(commit=False)
        ponto.aprovado = False  
        ponto.save()

  
        admins_emails = [email for _, email in settings.ADMINS]
        if admins_emails:
            send_mail(
                subject=f'[Apoio BH] Nova sugestão: {ponto.nome}',
                message=(
                    f'Um novo local foi sugerido e aguarda aprovação.\n\n'
                    f'Nome: {ponto.nome}\n'
                    f'Categoria: {ponto.get_categoria_display()}\n'
                    f'Endereço: {ponto.endereco}\n'
                    f'Horário: {ponto.horario}\n\n'
                    f'Acesse o admin para aprovar:\n'
                    f'{settings.SITE_URL}/admin/pontos/pontodeapoio/'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=admins_emails,
                fail_silently=True,  
            )

        messages.success(request, 'Sugestão enviada! Será revisada em breve.')
        return redirect('mapa')

    return render(request, 'pontos/cadastrar.html', {'form': form})

def api_pontos(request):
    categoria   = request.GET.get('categoria')
    publico_alvo = request.GET.get('publico_alvo')

    pontos = PontoDeApoio.objects.filter(aprovado=True)
    if categoria:
        pontos = pontos.filter(categoria=categoria)
    if publico_alvo and publico_alvo != 'todos':
        pontos = pontos.filter(publico_alvo=publico_alvo)

    data = list(pontos.values(
        'id', 'nome', 'endereco', 'latitude', 'longitude',
        'categoria', 'horario', 'gratuito', 'publico_alvo'
    ))
    from django.http import JsonResponse
    return JsonResponse(data, safe=False)