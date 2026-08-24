from src.models.OrdemServico import OrdemServico
from src.services.OrdemServicoService import OrdemServicoService


class OrdemServicoController:
    def __init__(self, service=None):
        self.service = service or OrdemServicoService()

    def listar(self):
        return self.service.listar()

    def listar_abertas(self):
        return self.service.listar_abertas()

    def criar(self, ordem: OrdemServico):
        return self.service.criar(ordem)

    def adicionar_item(self, id_ordem: int, id_servico: int, quantidade: int, preco_unitario: float):
        return self.service.adicionar_item(id_ordem, id_servico, quantidade, preco_unitario)

    def finalizar(self, id_ordem: int):
        return self.service.finalizar(id_ordem)
