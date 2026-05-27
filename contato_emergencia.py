from datetime import date
from contato import Contato

class ContatoEmergencia(Contato):
    __slots__ = ['_prioridade']

    def __init__(self, nome: str, telefone: str, datanasc: date, email: str, prioridade:True):
        super().__init__(nome, telefone, datanasc, email)
        self._prioridade = prioridade

    @property
    def prioridade(self) -> bool:
        return self._prioridade

    def __str__(self) -> str:
        status_prioridade = "Sim" if self._prioridade else "Não"
        return super().__str__() + f"\nEmergência Prioritária: {status_prioridade}"
