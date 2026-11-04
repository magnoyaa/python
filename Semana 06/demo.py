from modelos import (
    Banco,
    Cliente,
    Conta,
    ContaCorrente,
    ContaPoupanca,
    SaldoInsuficienteError,
)


def titulo(texto):
    print()
    print("=" * 70)
    print(texto)
    print("=" * 70)


def main():
    titulo("1. CRIANDO CLIENTES")
    clientes = [
        Cliente("Joao Silva", "joao.silva@email.com", 28),
        Cliente("Maria Souza", "maria.souza@email.com", 35),
        Cliente("Carlos Lima", "carlos.lima@email.com", 42),
        Cliente("Ana Pereira", "ana.pereira@email.com", 31),
        Cliente("Pedro Alves", "pedro.alves@email.com", 24),
    ]
    for cliente in clientes:
        print(cliente)

    titulo("2. CRIANDO CONTAS E O BANCO")
    contas = [
        ContaCorrente(1001, clientes[0], 1500, 1000),
        ContaCorrente(1002, clientes[1], 800, 500),
        ContaCorrente(1003, clientes[2], 3200, 2000),
        ContaCorrente(1004, clientes[3], 150, 300),
        ContaPoupanca(2001, clientes[0], 5000, 0.005),
        ContaPoupanca(2002, clientes[1], 12000, 0.006),
        ContaPoupanca(2003, clientes[4], 300, 0.004),
    ]
    banco = Banco("Banco Sprint", contas)
    for conta in banco.contas:
        print(conta)
    print()
    print(banco)
    print(repr(banco))
    print(repr(contas[0]))
    print(repr(clientes[0]))

    titulo("3. POLIMORFISMO: SACAR R$ 200 EM TODAS AS CONTAS")
    for conta in banco.contas:
        try:
            conta.sacar(200)
        except SaldoInsuficienteError as erro:
            print(f"conta {conta.numero} ({type(conta).__name__}): ERRO - {erro}")
        else:
            print(f"conta {conta.numero} ({type(conta).__name__}): saque ok, saldo R$ {conta.saldo:.2f}")

    titulo("4. POLIMORFISMO: FIM DO MES")
    for conta in banco.contas:
        variacao = conta.fim_do_mes()
        print(f"conta {conta.numero} ({type(conta).__name__}): {variacao:+.2f} -> saldo R$ {conta.saldo:.2f}")

    titulo("5. COMPARACAO (__lt__) E IGUALDADE (__eq__)")
    ordenadas = sorted(banco.contas)
    print("contas do menor para o maior saldo:")
    for conta in ordenadas:
        print(f"  {conta.numero} - R$ {conta.saldo:.2f}")
    print(f"conta com maior saldo: {max(banco.contas).numero}")
    print(f"conta 1001 < conta 2001? {contas[0] < contas[4]}")
    print(f"ContaCorrente(1001) == conta 1001? {ContaCorrente(1001, clientes[1]) == contas[0]}")
    print(f"conta 1001 == conta 1002? {contas[0] == contas[1]}")
    mesmo_cliente = Cliente("Joao S.", "JOAO.SILVA@email.com", 29)
    print(f"clientes com mesmo email sao iguais? {mesmo_cliente == clientes[0]}")

    titulo("6. ENTRADAS INVALIDAS")
    testes = [
        ("email invalido", lambda: Cliente("Teste", "email@@invalido", 30)),
        ("idade menor de 18", lambda: Cliente("Teste", "teste@email.com", 15)),
        ("nome vazio", lambda: Cliente(" ", "teste@email.com", 30)),
        ("saldo inicial negativo", lambda: ContaCorrente(3001, clientes[0], -100)),
        ("taxa de rendimento absurda", lambda: ContaPoupanca(3002, clientes[0], 100, 5)),
        ("numero de conta invalido", lambda: ContaCorrente(-5, clientes[0], 100)),
        ("titular que nao e Cliente", lambda: ContaCorrente(3003, "Joao", 100)),
        ("instanciar classe abstrata", lambda: Conta(3004, clientes[0], 100)),
        ("conta duplicada no banco", lambda: banco.adicionar_conta(ContaCorrente(1001, clientes[3]))),
        ("deposito negativo", lambda: contas[0].depositar(-50)),
        ("saque acima do limite", lambda: contas[2].sacar(5000)),
        ("saque maior que o saldo", lambda: contas[3].sacar(200)),
        ("conta inexistente", lambda: banco.buscar_conta(9999)),
    ]
    for descricao, acao in testes:
        try:
            acao()
        except (ValueError, TypeError, SaldoInsuficienteError) as erro:
            print(f"[OK] {descricao}: {type(erro).__name__} - {erro}")
        else:
            print(f"[FALHOU] {descricao}: nao deu erro")

    titulo("7. RESUMO FINAL")
    print(banco)
    print(f"total de contas: {len(banco)}")


if __name__ == "__main__":
    main()
