from src.config.database import get_connection
from src.models.Servico import Servico


class ServicoRepository:
    def listar(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM servicos ORDER BY nome_servico")
            rows = cursor.fetchall()
            return [Servico(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def listar_para_combo(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT id_servico, nome_servico, preco_servico FROM servicos WHERE ativo = 1 ORDER BY nome_servico")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    def buscar_por_id(self, id_servico: int):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM servicos WHERE id_servico=%s", (id_servico,))
            row = cursor.fetchone()
            return Servico(**row) if row else None
        finally:
            cursor.close()
            conn.close()

    def criar(self, servico: Servico):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO servicos (nome_servico, descricao, preco_servico, tempo_estimado_min, ativo) VALUES (%s, %s, %s, %s, %s)",
                (servico.nome_servico, servico.descricao, servico.preco_servico, servico.tempo_estimado_min, servico.ativo),
            )
            conn.commit()
            servico.id_servico = cursor.lastrowid
            return servico
        finally:
            cursor.close()
            conn.close()

    def atualizar(self, servico: Servico):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE servicos SET nome_servico=%s, descricao=%s, preco_servico=%s, tempo_estimado_min=%s, ativo=%s WHERE id_servico=%s",
                (servico.nome_servico, servico.descricao, servico.preco_servico, servico.tempo_estimado_min, servico.ativo, servico.id_servico),
            )
            conn.commit()
            return servico
        finally:
            cursor.close()
            conn.close()

    def excluir(self, id_servico: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM servicos WHERE id_servico=%s", (id_servico,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()
