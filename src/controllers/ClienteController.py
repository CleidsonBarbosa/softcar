from src.models.Cliente import Cliente
from src.services.ClienteService import ClienteService


class ClienteController:
    def __init__(self, service=None):
        self.service = service or ClienteService()

    def listar(self):
        return self.service.listar()

    def buscar_por_id(self, id_cliente: int):
        return self.service.buscar_por_id(id_cliente)

    def buscar_por_texto(self, texto: str):
        return self.service.buscar_por_texto(texto)

    def criar(self, cliente: Cliente):
        return self.service.criar(cliente)

    def atualizar(self, cliente: Cliente):
        return self.service.atualizar(cliente)

    def excluir(self, id_cliente: int):
        return self.service.excluir(id_cliente)
