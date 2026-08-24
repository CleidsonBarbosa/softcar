from src.models.Estoque import Estoque
from src.services.EstoqueService import EstoqueService


class EstoqueController:
    def __init__(self, service=None):
        self.service = service or EstoqueService()

    def listar(self):
        return self.service.listar()

    def criar(self, estoque: Estoque):
        return self.service.criar(estoque)

    def atualizar(self, estoque: Estoque):
        return self.service.atualizar(estoque)

    def excluir(self, id_produto: int):
        return self.service.excluir(id_produto)
