from src.models.Servico import Servico
from src.repositories.ServicoRepository import ServicoRepository


class ServicoService:
    def __init__(self, repository=None):
        self.repository = repository or ServicoRepository()

    def listar(self):
        return self.repository.listar()

    def listar_para_combo(self):
        return self.repository.listar_para_combo()

    def buscar_por_id(self, id_servico: int):
        return self.repository.buscar_por_id(id_servico)

    def criar(self, servico: Servico):
        if not servico.nome_servico or servico.preco_servico is None:
            raise ValueError("Nome e preço do serviço são obrigatórios.")
        return self.repository.criar(servico)

    def atualizar(self, servico: Servico):
        return self.repository.atualizar(servico)

    def excluir(self, id_servico: int):
        return self.repository.excluir(id_servico)
