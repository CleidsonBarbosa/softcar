from src.models.Servico import Servico
from src.services.ServicoService import ServicoService


class ServicoController:
    def __init__(self, service=None):
        self.service = service or ServicoService()

    def listar(self):
        return self.service.listar()

    def listar_para_combo(self):
        return self.service.listar_para_combo()

    def buscar_por_id(self, id_servico: int):
        return self.service.buscar_por_id(id_servico)

    def criar(self, servico: Servico):
        return self.service.criar(servico)

    def atualizar(self, servico: Servico):
        return self.service.atualizar(servico)

    def excluir(self, id_servico: int):
        return self.service.excluir(id_servico)
