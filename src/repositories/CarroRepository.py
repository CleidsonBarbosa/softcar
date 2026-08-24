from src.config.database import get_connection
from src.models.Carro import Carro


class CarroRepository:
    def listar_por_cliente(self, id_cliente: int):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT c.* FROM carros c INNER JOIN clientes_carros cc ON cc.id_carro = c.id_carro WHERE cc.id_cliente = %s ORDER BY c.modelo",
                (id_cliente,),
            )
            rows = cursor.fetchall()
            return [Carro(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def criar(self, carro: Carro):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO carros (placa, marca, modelo, cor, ano) VALUES (%s, %s, %s, %s, %s)",
                (carro.placa, carro.marca, carro.modelo, carro.cor, carro.ano),
            )
            conn.commit()
            carro.id_carro = cursor.lastrowid
            return carro
        finally:
            cursor.close()
            conn.close()

    def atualizar(self, carro: Carro):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE carros SET placa=%s, marca=%s, modelo=%s, cor=%s, ano=%s WHERE id_carro=%s",
                (carro.placa, carro.marca, carro.modelo, carro.cor, carro.ano, carro.id_carro),
            )
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()

    def associar_ao_cliente(self, id_cliente: int, id_carro: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO clientes_carros (id_cliente, id_carro) VALUES (%s, %s)",
                (id_cliente, id_carro),
            )
            conn.commit()
            return True
        finally:
            cursor.close()
            conn.close()

    def excluir(self, id_carro: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM clientes_carros WHERE id_carro = %s", (id_carro,))
            cursor.execute("DELETE FROM carros WHERE id_carro = %s", (id_carro,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()

    def buscar_por_id(self, id_carro: int):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM carros WHERE id_carro=%s", (id_carro,))
            row = cursor.fetchone()
            return Carro(**row) if row else None
        finally:
            cursor.close()
            conn.close()
