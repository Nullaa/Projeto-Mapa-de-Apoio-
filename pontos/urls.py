from django.urls import path
from . import views

urlpatterns = [
    path('',              views.mapa,      name='mapa'),
    path('lista/',        views.lista,     name='lista'),
    path('cadastrar/',    views.cadastrar, name='cadastrar'),
    path('api/pontos/',   views.api_pontos, name='api_pontos'),
]