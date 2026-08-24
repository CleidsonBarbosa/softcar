from dataclasses import dataclass
from typing import Optional


@dataclass
class Carro:
    id_carro: Optional[int] = None
    placa: str = ""
    marca: str = ""
    modelo: str = ""
    cor: str = ""
    ano: Optional[int] = None
    created_at: Optional[str] = None
