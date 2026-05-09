from dataclasses import dataclass
from typing import List

@dataclass
class Solicitacao:
    nome: str
    inicio: str  
    fim: str

def agendar_intervalos(solicitacoes: List[Solicitacao]) -> List[Solicitacao]:

    if not solicitacoes:
        return []

    solicitacoes_ordenadas = sorted(solicitacoes, key=lambda s: s.fim)

    agendados = []

    atual = solicitacoes_ordenadas[0]
    agendados.append(atual)

    for proximo in solicitacoes_ordenadas[1:]:

        if proximo.inicio >= atual.fim:
            agendados.append(proximo)
            atual = proximo

    return agendados
