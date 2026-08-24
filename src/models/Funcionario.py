from dataclasses import dataclass
from typing import Optional


@dataclass
class Funcionario:
    id_func: Optional[int] = None
    nome_func: str = ""
    email_func: str = ""
    cpf_func: str = ""
    cargo: str = ""
    endereco_func: str = ""
    data_nascimento_func: Optional[str] = None
    telefone_func: str = ""
    senha: str = ""
    created_at: Optional[str] = None
