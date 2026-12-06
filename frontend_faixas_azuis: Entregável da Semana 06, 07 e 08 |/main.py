from abc import ABC, abstractmethod


class Cliente:
    """Cliente do banco."""

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor):
        if not isinstance(valor, str) or valor.strip() == "":
            raise ValueError("O nome não pode ser vazio.")
        self._nome = valor.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, valor):
        if not isinstance(valor, str) or "@" not in valor or "." not in valor.split("@")[-1]:
            raise ValueError(f"E-mail inválido: {valor}")
        self._email = valor

    def __str__(self):
        return f"{self.nome} ({self.email})"

    def __repr__(self):
        return f"Cliente('{self.nome}', '{self.email}')"

    def __eq__(self, outro):
        return isinstance(outro, Cliente) and self.email == outro.email


class Conta(ABC):
    """Classe abstrata que representa uma conta bancária."""

    def __init__(self, numero, titular, saldo=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    @property
    def numero(self):
        return self._numero

    @numero.setter
    def numero(self, valor):
        if not isinstance(valor, int) or valor <= 0:
            raise ValueError("O número da conta deve ser um inteiro positivo.")
        self._numero = valor

    @property
    def titular(self):
        return self._titular

    @titular.setter
    def titular(self, valor):
        if not isinstance(valor, Cliente):
            raise TypeError("O titular deve ser um Cliente.")
        self._titular = valor

    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("O saldo não pode ser negativo.")
        self._saldo = valor

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("O valor do depósito deve ser maior que zero.")
        self.saldo = self.saldo + valor

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("O valor do saque deve ser maior que zero.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo = self.saldo - valor

    @abstractmethod
    def calcular_fechamento_mensal(self):
        """Retorna o valor que será somado (ou subtraído) do saldo no mês."""

    def __str__(self):
        return f"Conta {self.numero} - {self.titular.nome} - Saldo: R$ {self.saldo:.2f}"

    def __repr__(self):
        return f"{type(self).__name__}({self.numero}, {self.titular!r}, {self.saldo})"

    def __eq__(self, outro):
        return isinstance(outro, Conta) and self.numero == outro.numero

    def __lt__(self, outro):
        return self.saldo < outro.saldo


class ContaCorrente(Conta):
    """Conta corrente: cobra uma tarifa de manutenção por mês."""

    def __init__(self, numero, titular, saldo=0, tarifa=15):
        super().__init__(numero, titular, saldo)
        self.tarifa = tarifa

    @property
    def tarifa(self):
        return self._tarifa

    @tarifa.setter
    def tarifa(self, valor):
        if valor < 0:
            raise ValueError("A tarifa não pode ser negativa.")
        self._tarifa = valor

    def calcular_fechamento_mensal(self):
        return -self.tarifa

    def __str__(self):
        return "Corrente | " + super().__str__()


class ContaPoupanca(Conta):
    """Conta poupança: rende uma taxa por mês."""

    def __init__(self, numero, titular, saldo=0, taxa=0.005):
        super().__init__(numero, titular, saldo)
        self.taxa = taxa

    @property
    def taxa(self):
        return self._taxa

    @taxa.setter
    def taxa(self, valor):
        if valor < 0 or valor > 1:
            raise ValueError("A taxa deve estar entre 0 e 1.")
        self._taxa = valor

    def calcular_fechamento_mensal(self):
        return self.saldo * self.taxa

    def __str__(self):
        return "Poupança | " + super().__str__()


# 4 clientes
c1 = Cliente("Ana Souza", "ana@email.com")
c2 = Cliente("Bruno Lima", "bruno@email.com")
c3 = Cliente("Carla Dias", "carla@email.com")
c4 = Cliente("Diego Alves", "diego@email.com")

# 6 contas (total de 10 objetos)
contas = [
    ContaCorrente(1, c1, 1000),
    ContaPoupanca(2, c1, 5000),
    ContaCorrente(3, c2, 250, tarifa=20),
    ContaPoupanca(4, c3, 800, taxa=0.01),
    ContaCorrente(5, c4, 10),
    ContaPoupanca(6, c4, 1500),
]

print("=== Contas criadas ===")
for conta in contas:
    print(conta)

print("\n=== Operações ===")
contas[0].depositar(500)
contas[0].sacar(200)
print(contas[0])

print("\n=== Polimorfismo: fechamento mensal ===")
for conta in contas:
    valor = conta.calcular_fechamento_mensal()
    print(f"{type(conta).__name__} {conta.numero}: {valor:+.2f}")

print("\n=== Contas ordenadas por saldo ===")
for conta in sorted(contas):
    print(conta)

print("\n=== Comparações ===")
print("Conta 1 == Conta 2?", contas[0] == contas[1])
print("Conta 3 < Conta 1?", contas[2] < contas[0])
print(repr(contas[0]))

print("\n=== Tratamento de erros ===")

try:
    Cliente("Fulano", "email-invalido")
except ValueError as erro:
    print("Erro:", erro)

try:
    Cliente("   ", "fulano@email.com")
except ValueError as erro:
    print("Erro:", erro)

try:
    ContaCorrente(7, c1, -100)
except ValueError as erro:
    print("Erro:", erro)

try:
    contas[4].sacar(5000)
except ValueError as erro:
    print("Erro:", erro)

try:
    contas[1].depositar(-50)
except ValueError as erro:
    print("Erro:", erro)

try:
    ContaPoupanca(8, "Fulano")
except TypeError as erro:
    print("Erro:", erro)

try:
    Conta(9, c1)
except TypeError as erro:
    print("Erro:", erro)
