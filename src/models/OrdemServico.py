from dataclasses import dataclass
from typing import Optional


@dataclass
class OrdemServico:
    id_ordem: Optional[int] = None
    id_cliente: int = 0
    id_carro: int = 0
    id_funcionario: Optional[int] = None
    data_hora: Optional[str] = None
    total: float = 0.0
    status: str = "aberto"
    observacoes: Optional[str] = None
