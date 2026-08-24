from src.config.database import get_connection
from src.models.Funcionario import Funcionario


class FuncionarioRepository:
    def autenticar(self, email: str, senha: str):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                "SELECT * FROM funcionarios WHERE email_func = %s AND senha = %s",
                (email, senha),
            )
            row = cursor.fetchone()
            if row is None:
                return None
            return Funcionario(**row)
        finally:
            cursor.close()
            conn.close()

    def listar(self):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM funcionarios ORDER BY nome_func")
            rows = cursor.fetchall()
            return [Funcionario(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def buscar_por_texto(self, texto: str):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            termo = f"%{texto}%"
            cursor.execute(
                "SELECT * FROM funcionarios WHERE nome_func LIKE %s OR email_func LIKE %s OR cpf_func LIKE %s OR cargo LIKE %s ORDER BY nome_func",
                (termo, termo, termo, termo),
            )
            rows = cursor.fetchall()
            return [Funcionario(**row) for row in rows]
        finally:
            cursor.close()
            conn.close()

    def criar(self, funcionario: Funcionario):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO funcionarios (nome_func, email_func, telefone_func, cpf_func, cargo, endereco_func, data_nascimento_func, senha) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)",
                (
                    funcionario.nome_func,
                    funcionario.email_func,
                    funcionario.telefone_func,
                    funcionario.cpf_func,
                    funcionario.cargo,
                    funcionario.endereco_func,
                    funcionario.data_nascimento_func,
                    funcionario.senha,
                ),
            )
            conn.commit()
            funcionario.id_func = cursor.lastrowid
            return funcionario
        finally:
            cursor.close()
            conn.close()

    def atualizar(self, funcionario: Funcionario):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE funcionarios SET nome_func=%s, email_func=%s, telefone_func=%s, cpf_func=%s, cargo=%s, endereco_func=%s, data_nascimento_func=%s, senha=%s WHERE id_func=%s",
                (
                    funcionario.nome_func,
                    funcionario.email_func,
                    funcionario.telefone_func,
                    funcionario.cpf_func,
                    funcionario.cargo,
                    funcionario.endereco_func,
                    funcionario.data_nascimento_func,
                    funcionario.senha,
                    funcionario.id_func,
                ),
            )
            conn.commit()
            return funcionario
        finally:
            cursor.close()
            conn.close()

    def excluir(self, id_func: int):
        conn = get_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM funcionarios WHERE id_func=%s", (id_func,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()
