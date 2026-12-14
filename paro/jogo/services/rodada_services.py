from random import choice
from ..models.rodada import Rodada
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction

class RodadaServices:
    @staticmethod
    def gerar_letra():
        letras = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        return choice(letras)

    @staticmethod
    def criar_rodadas(sala_id: int, tempo: int, num_rodada: int):
        from ..services.sala_services import SalaServices
        sala = SalaServices.buscar_sala_por_id(sala_id)
        if not sala:
            raise ObjectDoesNotExist("Sala inexistente. Impossível criar rodada")
        categorias = sala.categorias.all()
        categoria = choice(list(categorias))
        letra = RodadaServices.gerar_letra()
        rodada = Rodada(sala, tempo, letra, num_rodada, categoria)
        return rodada

    @staticmethod
    def buscar_rodada_por_id(rodada_id: int):
        rodada = Rodada.objects.filter(id=rodada_id).first()
        if not rodada:
            raise ObjectDoesNotExist("Rodada inexistente")
        return rodada

    @staticmethod
    def enviar_resposta(rodada_id: int, jogador_id: int, respostas: list):
        with transaction.atomic():
            rodada = RodadaServices.buscar_rodada_por_id(rodada_id)
            if not rodada:
                raise ObjectDoesNotExist("Rodada inexistente")
            sala = rodada.sala
            if not sala.jogadores.filter(id=jogador_id).exists():
                raise ValueError("Jogador não pertence a essa sala")
            letra = rodada.letra.lower()
            pontos = 0
            for resposta in respostas:
                resposta = (resposta or "").strip().lower() # valida se veio vazia
                if not resposta:
                    continue # se vazia, itera pra a próxima
                if resposta[0] == letra:
                    pontos += 10
            rodada.placar.pontuacoes[str(jogador_id)] = pontos
            rodada.placar.save(update_fields=['pontuacoes'])
        return pontos