from src.models.OrdemServico import OrdemServico
from src.repositories.OrdemServicoRepository import OrdemServicoRepository


class OrdemServicoService:
    def __init__(self, repository=None):
        self.repository = repository or OrdemServicoRepository()

    def listar(self):
        return self.repository.listar()

    def listar_abertas(self):
        return self.repository.listar_abertas()

    def criar(self, ordem: OrdemServico):
        if not ordem.id_cliente or not ordem.id_carro:
            raise ValueError("Cliente e veículo são obrigatórios.")
        return self.repository.criar(ordem)

    def adicionar_item(self, id_ordem: int, id_servico: int, quantidade: int, preco_unitario: float):
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que zero.")
        return self.repository.adicionar_item(id_ordem, id_servico, quantidade, preco_unitario)

    def finalizar(self, id_ordem: int):
        return self.repository.finalizar(id_ordem)
