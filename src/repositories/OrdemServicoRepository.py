from src.config.database import get_connection
from src.models.OrdemServico import OrdemServico


class OrdemServicoRepository:
    def listar(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM ordem_servico ORDER BY data_hora DESC")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def listar_abertas(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                """
                SELECT os.id_ordem, c.nome_cliente AS cliente, cr.placa AS carro, os.total, os.data_hora
                FROM ordem_servico os
                JOIN clientes c ON c.id_cliente = os.id_cliente
                LEFT JOIN carros cr ON cr.id_carro = os.id_carro
                WHERE os.status = 'aberto'
                ORDER BY os.data_hora DESC
                """
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def criar(self, ordem: OrdemServico):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO ordem_servico (id_cliente, id_carro, id_funcionario, total, status, observacoes) VALUES (%s, %s, %s, %s, %s, %s)",
                (ordem.id_cliente, ordem.id_carro, ordem.id_funcionario, ordem.total, ordem.status, ordem.observacoes),
            )
            conn.commit()
            ordem.id_ordem = cursor.lastrowid
            return ordem
        finally:
            cursor.close()
            conn.close()

    def adicionar_item(self, id_ordem: int, id_servico: int, quantidade: int, preco_unitario: float):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            subtotal = quantidade * preco_unitario
            cursor.execute(
                "INSERT INTO ordem_servico_itens (id_ordem, id_servico, quantidade, preco_unitario, subtotal) VALUES (%s, %s, %s, %s, %s)",
                (id_ordem, id_servico, quantidade, preco_unitario, subtotal),
            )
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()

    def finalizar(self, id_ordem: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE ordem_servico SET status='finalizado' WHERE id_ordem=%s", (id_ordem,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()
