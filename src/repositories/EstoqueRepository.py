from src.config.database import get_connection
from src.models.Estoque import Estoque


class EstoqueRepository:
    def listar(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM estoque ORDER BY tipo, nome_produto")
            rows = cursor.fetchall()
            return [Estoque(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def criar(self, estoque: Estoque):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO estoque (nome_produto, tipo, quantidade, preco_unitario, unidade, status) VALUES (%s, %s, %s, %s, %s, %s)",
                (estoque.nome_produto, estoque.tipo, estoque.quantidade, estoque.preco_unitario, estoque.unidade, estoque.status),
            )
            conn.commit()
            estoque.id_produto = cursor.lastrowid
            return estoque
        finally:
            cursor.close()
            conn.close()

    def atualizar(self, estoque: Estoque):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE estoque SET nome_produto=%s, tipo=%s, quantidade=%s, preco_unitario=%s, unidade=%s, status=%s WHERE id_produto=%s",
                (estoque.nome_produto, estoque.tipo, estoque.quantidade, estoque.preco_unitario, estoque.unidade, estoque.status, estoque.id_produto),
            )
            conn.commit()
            return estoque
        finally:
            cursor.close()
            conn.close()

    def excluir(self, id_produto: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM estoque WHERE id_produto=%s", (id_produto,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()
