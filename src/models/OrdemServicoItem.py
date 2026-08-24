from dataclasses import dataclass
from typing import Optional


@dataclass
class OrdemServicoItem:
    id_item: Optional[int] = None
    id_ordem: int = 0
    id_servico: int = 0
    quantidade: int = 1
    preco_unitario: float = 0.0
    subtotal: float = 0.0
