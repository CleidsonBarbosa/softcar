from src.repositories.DashboardRepository import DashboardRepository


class DashboardService:
    def __init__(self, repository=None):
        self.repository = repository or DashboardRepository()

    def contar_servicos_agendados(self) -> int:
        return self.repository.contar_servicos_agendados()

    def contar_servicos_realizados(self) -> int:
        return self.repository.contar_servicos_realizados()

    def contar_clientes(self) -> int:
        return self.repository.contar_clientes()

    def contar_veiculos(self) -> int:
        return self.repository.contar_veiculos()

    def calcular_total_recebido(self) -> float:
        return self.repository.calcular_total_recebido()
