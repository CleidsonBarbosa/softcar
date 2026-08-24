from src.config.database import get_connection


class DashboardRepository:
    def contar_servicos_agendados(self) -> int:
        return self._executar_contagem("SELECT COUNT(*) FROM ordem_servico WHERE status = 'aberto'")

    def contar_servicos_realizados(self) -> int:
        return self._executar_contagem("SELECT COUNT(*) FROM ordem_servico WHERE status = 'finalizado'")

    def contar_clientes(self) -> int:
        return self._executar_contagem("SELECT COUNT(*) FROM clientes")

    def contar_veiculos(self) -> int:
        return self._executar_contagem("SELECT COUNT(*) FROM carros")

    def calcular_total_recebido(self) -> float:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT COALESCE(SUM(total), 0) FROM ordem_servico WHERE status = 'finalizado'")
            resultado = cursor.fetchone()
            return float(resultado[0]) if resultado and resultado[0] is not None else 0.0
        finally:
            cursor.close()
            conn.close()

    def _executar_contagem(self, query: str) -> int:
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(query)
            resultado = cursor.fetchone()
            return int(resultado[0]) if resultado and resultado[0] is not None else 0
        finally:
            cursor.close()
            conn.close()
