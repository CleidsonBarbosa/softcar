from dataclasses import dataclass
from typing import Optional


@dataclass
class Servico:
    id_servico: Optional[int] = None
    nome_servico: str = ""
    descricao: Optional[str] = None
    preco_servico: float = 0.0
    tempo_estimado_min: Optional[int] = None
    ativo: int = 1
    created_at: Optional[str] = None
