from src.config.database import get_connection
from src.models.Cliente import Cliente


class ClienteRepository:
    def listar(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM clientes ORDER BY nome_cliente")
            rows = cursor.fetchall()
            return [Cliente(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def buscar_por_id(self, id_cliente: int):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM clientes WHERE id_cliente=%s", (id_cliente,))
            row = cursor.fetchone()
            return Cliente(**row) if row else None
        finally:
            cursor.close()
            conn.close()

    def buscar_por_texto(self, texto: str):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            termo = f"%{texto}%"
            cursor.execute(
                "SELECT * FROM clientes WHERE nome_cliente LIKE %s OR email_cliente LIKE %s OR cpf LIKE %s ORDER BY nome_cliente",
                (termo, termo, termo),
            )
            rows = cursor.fetchall()
            return [Cliente(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def criar(self, cliente: Cliente):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clientes (nome_cliente, email_cliente, telefone_cliente, cpf, endereco, data_nascimento) VALUES (%s, %s, %s, %s, %s, %s)",
                (
                    cliente.nome_cliente,
                    cliente.email_cliente,
                    cliente.telefone_cliente,
                    cliente.cpf,
                    cliente.endereco,
                    cliente.data_nascimento,
                ),
            )
            conn.commit()
            cliente.id_cliente = cursor.lastrowid
            return cliente
        finally:
            cursor.close()
            conn.close()

    def atualizar(self, cliente: Cliente):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE clientes SET nome_cliente=%s, email_cliente=%s, telefone_cliente=%s, cpf=%s, endereco=%s, data_nascimento=%s WHERE id_cliente=%s",
                (
                    cliente.nome_cliente,
                    cliente.email_cliente,
                    cliente.telefone_cliente,
                    cliente.cpf,
                    cliente.endereco,
                    cliente.data_nascimento,
                    cliente.id_cliente,
                ),
            )
            conn.commit()
            return cliente
        finally:
            cursor.close()
            conn.close()

    def excluir(self, id_cliente: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clientes WHERE id_cliente=%s", (id_cliente,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()
