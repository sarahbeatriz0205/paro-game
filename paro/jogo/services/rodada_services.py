from random import choice
from ..models.rodada import Rodada
from django.core.exceptions import ObjectDoesNotExist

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

