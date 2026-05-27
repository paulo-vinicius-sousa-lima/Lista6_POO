from datetime import date

class Contato:
    __slots__ = ('_nome', '_telefone', '_datanasc', '_email')

    def __init__(self, nome: str, telefone: str, datanasc: date, email: str):
        self._nome = nome
        self._telefone = telefone
        self._datanasc = datanasc
        self._email = email

    @property
    def nome(self) -> str:
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        if not valor.strip():
            raise ValueError("O nome não pode ser vazio.")
        self._nome = valor

    @property
    def telefone(self) -> str:
        return self._telefone

    @telefone.setter
    def telefone(self, valor: str):
        self._telefone = valor

    @property
    def datanasc(self) -> date:
        return self._datanasc

    @datanasc.setter
    def datanasc(self, valor: date):
        if not isinstance(valor, date):
            raise TypeError("A data de nascimento deve ser um objeto datetime.date.")
        self._datanasc = valor

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, valor: str):
        self._email = valor

    def __str__(self) -> str:
        data_formatada = self._datanasc.strftime('%d/%m/%Y')
        return (
            f"Nome: {self._nome}\n"
            f"Telefone: {self._telefone}\n"
            f"Data de Nascimento: {data_formatada}\n"
            f"E-mail: {self._email}"
        )
