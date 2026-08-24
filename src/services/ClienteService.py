from src.models.Cliente import Cliente
from src.repositories.ClienteRepository import ClienteRepository


class ClienteService:
    def __init__(self, repository=None):
        self.repository = repository or ClienteRepository()

    def listar(self):
        return self.repository.listar()

    def buscar_por_id(self, id_cliente: int):
        return self.repository.buscar_por_id(id_cliente)

    def buscar_por_texto(self, texto: str):
        if not texto:
            return self.listar()
        return self.repository.buscar_por_texto(texto)

    def criar(self, cliente: Cliente):
        if not cliente.nome_cliente or not cliente.email_cliente:
            raise ValueError("Nome e e-mail do cliente são obrigatórios.")
        return self.repository.criar(cliente)

    def atualizar(self, cliente: Cliente):
        return self.repository.atualizar(cliente)

    def excluir(self, id_cliente: int):
        return self.repository.excluir(id_cliente)
