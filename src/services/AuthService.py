from src.repositories.FuncionarioRepository import FuncionarioRepository


class AuthService:
    def __init__(self, repository=None):
        self.repository = repository or FuncionarioRepository()

    def autenticar(self, email: str, senha: str):
        if not email or not senha:
            return None
        return self.repository.autenticar(email.strip(), senha)
