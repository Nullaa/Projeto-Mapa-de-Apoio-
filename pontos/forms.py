from django import forms
from .models import PontoDeApoio

class PontoDeApoioForm(forms.ModelForm):
    class Meta:
        model = PontoDeApoio
        fields = [
            'nome', 'categoria', 'descricao', 'endereco',
            'latitude', 'longitude', 'horario',
            'gratuito', 'separacao_genero', 'aceita_animais',
        ]
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 3}),
            'latitude':  forms.NumberInput(attrs={'step': '0.000001', 'placeholder': '-19.912998'}),
            'longitude': forms.NumberInput(attrs={'step': '0.000001', 'placeholder': '-43.940933'}),
        }