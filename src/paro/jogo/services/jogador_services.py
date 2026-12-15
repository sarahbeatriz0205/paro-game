from ..models.jogador import Jogador
from auth.service import AuthService
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.core.exceptions import ObjectDoesNotExist

class JogadorServices:
    # se o jogador entrar por código, vai ser chamando
    # se o jogador for tentar entrar por meio da listagem de salas, vai ser chamado
    @staticmethod
    def criar_jogador(nome: str):
        if not nome:
            raise ValidationError("Nome obrigatório")
        jogador = Jogador(nome=nome)
        jogador.save()

    @staticmethod
    def criar_jogador_organizador(username: str, password: str, foto=None):
        if not username:
            raise ValidationError("Nome obrigatório")
        if not password:
            raise ValidationError("Senha obrigatória")
        Organizador = get_user_model()
        organizador = Organizador(username=username, password=password, foto=foto)
        organizador.set_password(password)
        organizador.save()
        AuthService.criar_jogador_para_organizador(organizador)
        

    @staticmethod
    def buscar_jogador(id: int):
        jogador = Jogador.objects.filter(id=id).first()
        if not jogador:
            raise ObjectDoesNotExist(f"Jogador com id {id} não existe")
        return jogador

    @staticmethod
    def buscar_jogador_por_nome(nome: str):
        jogador = Jogador.objects.filter(nome=nome).first()
        if not jogador: 
            raise ObjectDoesNotExist(f"Jogador de nome {nome} não existe")
        return jogador