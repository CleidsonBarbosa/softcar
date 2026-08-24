from src.models.Funcionario import Funcionario
from src.repositories.FuncionarioRepository import FuncionarioRepository


class FuncionarioService:
    def __init__(self, repository=None):
        self.repository = repository or FuncionarioRepository()

    def listar(self):
        return self.repository.listar()

    def buscar_por_texto(self, texto: str):
        if not texto:
            return self.listar()
        return self.repository.buscar_por_texto(texto)

    def criar(self, funcionario: Funcionario):
        if not funcionario.nome_func or not funcionario.email_func:
            raise ValueError("Nome e e-mail do funcionário são obrigatórios.")
        return self.repository.criar(funcionario)

    def atualizar(self, funcionario: Funcionario):
        return self.repository.atualizar(funcionario)

    def excluir(self, id_func: int):
        return self.repository.excluir(id_func)
