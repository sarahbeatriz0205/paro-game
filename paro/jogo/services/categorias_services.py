from ..models.categoria import Categoria
from django.core.exceptions import ValidationError
from django.core.exceptions import ObjectDoesNotExist

class CategoriasServices:
    @staticmethod
    def adicionar_categoria(nome: str):
        if not nome:
            raise ValidationError("Indique o nome da categoria se quiser adicionar uma")
        categoria = Categoria(nome=nome)
        categoria.save()
        return categoria