from .models import Organizador
from jogo.models.jogador import Jogador

class AuthService:
    @staticmethod
    def criar_jogador_para_organizador(organizador: Organizador):
        busca = Jogador.objects.filter(organizador=organizador).first()
        if busca:
            return busca
        jogador = Jogador(nome=organizador.username, organizador=organizador)
        jogador.save()
        return jogador