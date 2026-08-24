from src.models.Funcionario import Funcionario
from src.services.FuncionarioService import FuncionarioService


class FuncionarioController:
    def __init__(self, service=None):
        self.service = service or FuncionarioService()

    def listar(self):
        return self.service.listar()

    def buscar_por_texto(self, texto: str):
        return self.service.buscar_por_texto(texto)

    def criar(self, funcionario: Funcionario):
        return self.service.criar(funcionario)

    def atualizar(self, funcionario: Funcionario):
        return self.service.atualizar(funcionario)

    def excluir(self, id_func: int):
        return self.service.excluir(id_func)
