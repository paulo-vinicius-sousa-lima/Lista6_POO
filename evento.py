from datetime import date
from contato import Contato

class Evento:
    _total_eventos = 0

    def __init__(self, descricao: str, data_inicio: date, data_fim: date, contato_associado: Contato):
        self._descricao = descricao
        self._data_inicio = data_inicio
        self._data_fim = data_fim
        self._contato_associado = contato_associado
        
        Evento._total_eventos += 1

    def get_informacoes(self) -> str:
        inicio_f = self._data_inicio.strftime('%d/%m/%Y')
        fim_f = self._data_fim.strftime('%d/%m/%Y')
        return (
            f"Evento: {self._descricao}\n"
            f"Período: {inicio_f} até {fim_f}\n"
            f"Contato Associado: {self._contato_associado.nome}"
        )

    @staticmethod
    def get_total_eventos() -> int:
        return Evento._total_eventos