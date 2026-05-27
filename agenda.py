from contato import Contato
from evento import Evento

class Agenda:
    _lista_contatos: list[Contato] = []
    _lista_eventos: list[Evento] = []

    def __init__(self, item=None):
        if isinstance(item, Contato):
            Agenda._lista_contatos.append(item)
        elif isinstance(item, Evento):
            Agenda._lista_eventos.append(item)

    @staticmethod
    def contatos() -> list[Contato]:
        return Agenda._lista_contatos

    @staticmethod
    def eventos() -> list[Evento]:
        return Agenda._lista_eventos