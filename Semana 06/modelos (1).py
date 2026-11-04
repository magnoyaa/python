import re
from abc import ABC, abstractmethod


class SaldoInsuficienteError(Exception):
    pass


class Cliente:
    def __init__(self, nome, email, idade):
        self.nome = nome
        self.email = email
        self.idade = idade

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or len(valor.strip()) < 2:
            raise ValueError("nome deve ter pelo menos 2 caracteres")
        self._nome = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        padrao = r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$"
        if not isinstance(valor, str) or not re.match(padrao, valor):
            raise ValueError(f"email invalido: {valor}")
        self._email = valor.lower()

    @property
    def idade(self):
        return self._idade

    @idade.setter
    def idade(self, valor):
        if not isinstance(valor, int) or valor < 18 or valor > 120:
            raise ValueError(f"idade invalida: {valor} (precisa ser entre 18 e 120)")
        self._idade = valor

    def __str__(self):
        return f"{self.nome} ({self.idade} anos) - {self.email}"

    def __repr__(self):
        return f"Cliente(nome={self.nome!r}, email={self.email!r}, idade={self.idade!r})"

    def __eq__(self, outro):
        if not isinstance(outro, Cliente):
            return NotImplemented
        return self.email == outro.email

    def __hash__(self):
        return hash(self.email)


class Conta(ABC):
    def __init__(self, numero, titular, saldo=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if not isinstance(valor, int) or isinstance(valor, bool) or valor <= 0:
            raise ValueError(f"numero da conta invalido: {valor}")
        self._numero = valor

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, valor):
        if not isinstance(valor, Cliente):
            raise TypeError("o titular precisa ser um Cliente")
        self._titular = valor

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if not isinstance(valor, (int, float)):
            raise TypeError(f"saldo precisa ser numero, recebeu {type(valor).__name__}")
        if valor < 0:
            raise ValueError(f"saldo nao pode ser negativo: {valor}")
        self._saldo = valor

    def _checar_valor(self, valor):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"o valor precisa ser maior que zero: {valor}")

    def depositar(self, valor):
        self._checar_valor(valor)
        self.saldo += valor

    @abstractmethod
    def sacar(self, valor):
        pass

    @abstractmethod
    def fim_do_mes(self):
        pass

    def __str__(self):
        return f"Conta {self.numero} | {self.titular.nome} | saldo R$ {self.saldo:.2f}"

    def __repr__(self):
        return f"{type(self).__name__}(numero={self.numero!r}, titular={self.titular.nome!r}, saldo={self.saldo!r})"

    def __eq__(self, outro):
        if not isinstance(outro, Conta):
            return NotImplemented
        return self.numero == outro.numero

    def __lt__(self, outro):
        if not isinstance(outro, Conta):
            return NotImplemented
        return self.saldo < outro.saldo

    def __hash__(self):
        return hash(self.numero)


class ContaCorrente(Conta):
    TAXA_SAQUE = 2.5
    TARIFA_MENSAL = 15.0

    def __init__(self, numero, titular, saldo=0, limite_saque=1000):
        super().__init__(numero, titular, saldo)
        self.limite_saque = limite_saque

    @property
    def limite_saque(self):
        return self._limite_saque

    @limite_saque.setter
    def limite_saque(self, valor):
        if not isinstance(valor, (int, float)) or valor <= 0:
            raise ValueError(f"limite de saque invalido: {valor}")
        self._limite_saque = valor

    def sacar(self, valor):
        self._checar_valor(valor)
        if valor > self.limite_saque:
            raise ValueError(f"valor acima do limite de saque (R$ {self.limite_saque:.2f})")
        total = valor + self.TAXA_SAQUE
        if total > self.saldo:
            raise SaldoInsuficienteError(
                f"saldo insuficiente: precisa de R$ {total:.2f} e tem R$ {self.saldo:.2f}"
            )
        self.saldo -= total
        return valor

    def fim_do_mes(self):
        tarifa = min(self.TARIFA_MENSAL, self.saldo)
        self.saldo -= tarifa
        return -tarifa

    def __str__(self):
        return f"[Corrente] {super().__str__()} | limite de saque R$ {self.limite_saque:.2f}"


class ContaPoupanca(Conta):
    def __init__(self, numero, titular, saldo=0, taxa_rendimento=0.005):
        super().__init__(numero, titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    @property
    def taxa_rendimento(self):
        return self._taxa_rendimento

    @taxa_rendimento.setter
    def taxa_rendimento(self, valor):
        if not isinstance(valor, (int, float)) or valor <= 0 or valor > 0.1:
            raise ValueError(f"taxa de rendimento invalida: {valor} (precisa ficar entre 0 e 0.1)")
        self._taxa_rendimento = valor

    def sacar(self, valor):
        self._checar_valor(valor)
        if valor > self.saldo:
            raise SaldoInsuficienteError(
                f"saldo insuficiente: quer sacar R$ {valor:.2f} e tem R$ {self.saldo:.2f}"
            )
        self.saldo -= valor
        return valor

    def fim_do_mes(self):
        rendimento = self.saldo * self.taxa_rendimento
        self.saldo += rendimento
        return rendimento

    def __str__(self):
        return f"[Poupanca] {super().__str__()} | rendimento {self.taxa_rendimento * 100:.2f}% a.m."


class Banco:
    def __init__(self, nome, contas=None):
        self.nome = nome
        self._contas = []
        if contas is None:
            contas = []
        for conta in contas:
            self.adicionar_conta(conta)

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("o banco precisa ter um nome")
        self._nome = valor.strip()

    @property
    def contas(self):
        return list(self._contas)

    def adicionar_conta(self, conta):
        if not isinstance(conta, Conta):
            raise TypeError("so e possivel adicionar objetos do tipo Conta")
        if conta in self._contas:
            raise ValueError(f"ja existe uma conta com o numero {conta.numero}")
        self._contas.append(conta)

    def buscar_conta(self, numero):
        for conta in self._contas:
            if conta.numero == numero:
                return conta
        raise ValueError(f"conta {numero} nao encontrada")

    def total_depositado(self):
        return sum(conta.saldo for conta in self._contas)

    def __len__(self):
        return len(self._contas)

    def __str__(self):
        return f"{self.nome}: {len(self)} contas, total R$ {self.total_depositado():.2f}"

    def __repr__(self):
        return f"Banco(nome={self.nome!r}, contas={len(self)})"
