from src.services.AuthService import AuthService


class AuthController:
    def __init__(self, service=None):
        self.service = service or AuthService()

    def login(self, email: str, senha: str):
        if not email or not senha:
            raise ValueError("Email e senha são obrigatórios.")
        return self.service.autenticar(email, senha)
