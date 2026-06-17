#Cintia Nunes Matricula:2021101017
from django.db import models

CATEGORIAS = [
    ('refeicao_gratis', 'Refeição Grátis'),
    ('baixo_custo',     'Alimentação de Baixo Custo'),
    ('pernoite',        'Pernoite / Acolhimento'),
]

PUBLICO_ALVO = [
    ('masculino', 'Masculino'),
    ('feminino',  'Feminino'),
    ('misto',     'Misto / Todos'),
]


class PontoDeApoio(models.Model):
    nome      = models.CharField(max_length=200, verbose_name='Nome')
    endereco  = models.CharField(max_length=300, verbose_name='Endereço')
    latitude  = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, verbose_name='Categoria')
    descricao = models.TextField(blank=True, verbose_name='Descrição')
    horario   = models.CharField(max_length=200, blank=True, verbose_name='Horário')
    gratuito  = models.BooleanField(default=False, verbose_name='Gratuito')
    aprovado  = models.BooleanField(default=False, verbose_name='Aprovado')
    denuncias = models.PositiveIntegerField(default=0, verbose_name='Denúncias')
    criado_em = models.DateTimeField(auto_now_add=True, null=True)


    separacao_genero = models.BooleanField(
        default=False, null=True, blank=True,
        verbose_name='Separação por gênero'
    )
    aceita_animais = models.BooleanField(
        default=False, null=True, blank=True,
        verbose_name='Aceita animais'
    )

    publico_alvo = models.CharField(
        max_length=15,
        choices=PUBLICO_ALVO,
        default='misto',
        verbose_name='Público-alvo',
        help_text='Gênero atendido por este ponto de apoio.'
    )

    class Meta:
        ordering          = ['-gratuito', 'nome']  
        verbose_name_plural = 'Pontos de Apoio'

    def __str__(self):
        return self.nome