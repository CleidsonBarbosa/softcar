from dataclasses import dataclass
from typing import Optional


@dataclass
class Estoque:
    id_produto: Optional[int] = None
    nome_produto: str = ""
    tipo: str = ""
    quantidade: int = 0
    preco_unitario: float = 0.0
    unidade: Optional[str] = None
    status: str = "ativo"
    created_at: Optional[str] = None
