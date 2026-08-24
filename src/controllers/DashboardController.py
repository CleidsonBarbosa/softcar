from src.services.DashboardService import DashboardService


class DashboardController:
    def __init__(self, service=None):
        self.service = service or DashboardService()

    def contar_servicos_agendados(self) -> int:
        return self.service.contar_servicos_agendados()

    def contar_servicos_realizados(self) -> int:
        return self.service.contar_servicos_realizados()

    def contar_clientes(self) -> int:
        return self.service.contar_clientes()

    def contar_veiculos(self) -> int:
        return self.service.contar_veiculos()

    def calcular_total_recebido(self) -> float:
        return self.service.calcular_total_recebido()
