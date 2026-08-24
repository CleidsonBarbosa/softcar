from src.models.Carro import Carro
from src.services.CarroService import CarroService


class CarroController:
    def __init__(self, service=None):
        self.service = service or CarroService()

    def listar_por_cliente(self, id_cliente: int):
        return self.service.listar_por_cliente(id_cliente)

    def criar(self, carro: Carro):
        return self.service.criar(carro)

    def atualizar(self, carro: Carro):
        return self.service.atualizar(carro)

    def associar_ao_cliente(self, id_cliente: int, id_carro: int):
        return self.service.associar_ao_cliente(id_cliente, id_carro)

    def excluir(self, id_carro: int):
        return self.service.excluir(id_carro)

    def buscar_por_id(self, id_carro: int):
        return self.service.buscar_por_id(id_carro)
