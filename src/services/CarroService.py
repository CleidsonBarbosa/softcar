from src.models.Carro import Carro
from src.repositories.CarroRepository import CarroRepository


class CarroService:
    def __init__(self, repository=None):
        self.repository = repository or CarroRepository()

    def listar_por_cliente(self, id_cliente: int):
        return self.repository.listar_por_cliente(id_cliente)

    def criar(self, carro: Carro):
        if not carro.placa or not carro.modelo:
            raise ValueError("Placa e modelo do veículo são obrigatórios.")
        return self.repository.criar(carro)

    def atualizar(self, carro: Carro):
        if not carro.id_carro:
            raise ValueError("Identificador do veículo é obrigatório.")
        if not carro.placa or not carro.modelo:
            raise ValueError("Placa e modelo do veículo são obrigatórios.")
        return self.repository.atualizar(carro)

    def associar_ao_cliente(self, id_cliente: int, id_carro: int):
        return self.repository.associar_ao_cliente(id_cliente, id_carro)

    def excluir(self, id_carro: int):
        if not id_carro:
            raise ValueError("Identificador do veículo é obrigatório.")
        return self.repository.excluir(id_carro)

    def buscar_por_id(self, id_carro: int):
        return self.repository.buscar_por_id(id_carro)
