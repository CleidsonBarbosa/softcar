from dataclasses import dataclass
from typing import Optional


@dataclass
class Cliente:
    id_cliente: Optional[int] = None
    nome_cliente: str = ""
    email_cliente: str = ""
    telefone_cliente: str = ""
    cpf: str = ""
    endereco: str = ""
    data_nascimento: Optional[str] = None
    created_at: Optional[str] = None
