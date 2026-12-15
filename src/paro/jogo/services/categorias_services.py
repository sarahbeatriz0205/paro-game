from ..models.categoria import Categoria
from django.core.exceptions import ValidationError
from django.core.exceptions import ObjectDoesNotExist

class CategoriasServices:
    @staticmethod
    def adicionar_categoria(nome: str):
        if not nome:
            raise ValidationError("Indique o nome da categoria se quiser adicionar uma")
        categoria_existe = CategoriasServices.buscar_categoria_por_nome(nome)
        if categoria_existe:
            return categoria_existe
        categoria = Categoria(nome=nome)
        categoria.save()
        return categoria

    @staticmethod
    def listar_categorias():
        return Categoria.objects.all()

    @staticmethod
    def buscar_categoria_por_nome(nome: str):
        return Categoria.objects.filter(nome=nome).first()