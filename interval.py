from dataclasses import dataclass, field
from typing import List, Tuple
import uuid

@dataclass
class Solicitacao:
    nome: str
    inicio: str
    fim: str
    maquina: str
    css_left: float = 0.0
    css_width: float = 0.0
    id: str = field(default_factory=lambda: uuid.uuid4().hex)

def agendar_intervalos(solicitacoes: List[Solicitacao]) -> Tuple[List[Solicitacao], List[Solicitacao]]:
    if not solicitacoes:
        return [], []

    solicitacoes_ordenadas = sorted(solicitacoes, key=lambda s: s.fim)

    agendados = []
    rejeitados = []
    
    atual = solicitacoes_ordenadas[0]
    agendados.append(atual)

    for proximo in solicitacoes_ordenadas[1:]:
        if proximo.inicio >= atual.fim:
            agendados.append(proximo)
            atual = proximo
        else:

            rejeitados.append(proximo)

    return agendados, rejeitados