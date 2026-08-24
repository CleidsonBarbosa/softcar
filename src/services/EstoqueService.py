from src.models.Estoque import Estoque
from src.repositories.EstoqueRepository import EstoqueRepository


class EstoqueService:
    def __init__(self, repository=None):
        self.repository = repository or EstoqueRepository()

    def listar(self):
        return self.repository.listar()

    def criar(self, estoque: Estoque):
        if not estoque.nome_produto or not estoque.tipo:
            raise ValueError("Nome e tipo do material são obrigatórios.")
        return self.repository.criar(estoque)

    def atualizar(self, estoque: Estoque):
        return self.repository.atualizar(estoque)

    def excluir(self, id_produto: int):
        return self.repository.excluir(id_produto)
