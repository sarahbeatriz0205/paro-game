from django.core.exceptions import ObjectDoesNotExist
from random import randint
from ..models.sala import Sala
from .jogador_services import JogadorServices
from .categorias_services import CategoriasServices
from .rodada_services import RodadaServices

class SalaServices:
    @staticmethod
    def listar_salas_ativadas():
        dados = Sala.objects.filter(ativada=True)
        return dados

    @staticmethod
    def entrar_na_sala(jogador_id: int, codigo: int):
        sala = Sala.objects.filter(codigo=codigo).first()
        jogador = JogadorServices.buscar_jogador(jogador_id)
        if not sala:
            raise ObjectDoesNotExist("Sala inexistente")
        if not jogador:
            raise ObjectDoesNotExist("Sala encontrada, mas jogador inexistente.")
        
        salaAtual = sala.jogadores.add(jogador)
        return salaAtual

    @staticmethod
    def gerar_codigo():
        return randint(00000, 99999)

    @staticmethod
    def criar_sala(qtd_rodadas: int, categorias: list, tempo: int, nome_organizador: str):
        codigo = SalaServices.gerar_codigo()
        sala = Sala(codigo=codigo, qtd_rodadas=qtd_rodadas)
        
        # adição do organizador como jogador
        jogador = JogadorServices.buscar_jogador_por_nome(nome_organizador)
        sala.save()
        sala.jogadores.add(jogador)
        for cat in categorias:
            c = CategoriasServices.adicionar_categoria(cat)
            sala.categorias.add(c)
        num_rodada = 1
        for i in range(qtd_rodadas):
            RodadaServices.criar_rodadas(sala.id, tempo, num_rodada)
            num_rodada += 1;
        return sala

    @staticmethod
    def buscar_sala_por_id(sala_id: int):
        sala = Sala.objects.filter(id=sala_id).first()
        if not sala:
            raise ObjectDoesNotExist("Sala inexistente")
        return sala