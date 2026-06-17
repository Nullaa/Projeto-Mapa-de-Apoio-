from django.contrib import admin
from .models import PontoDeApoio

@admin.register(PontoDeApoio)
class PontoAdmin(admin.ModelAdmin):
    list_display  = ['nome', 'categoria', 'aprovado', 'gratuito', 'criado_em']
    list_filter   = ['aprovado', 'categoria', 'gratuito']
    search_fields = ['nome', 'endereco']
    list_editable = ['aprovado']
    ordering      = ['aprovado', '-criado_em'] 