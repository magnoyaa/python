# Sistema de Contas Bancárias

Programa em Python que cria clientes e contas (corrente e poupança) para mostrar herança, polimorfismo, encapsulamento e classe abstrata. Para rodar: `python main.py`

## Diagrama de classes

```mermaid
classDiagram
    class Cliente {
        nome
        email
    }
    class Conta {
        <<abstract>>
        numero
        titular
        saldo
        depositar()
        sacar()
        calcular_fechamento_mensal()
    }
    class ContaCorrente {
        tarifa
    }
    class ContaPoupanca {
        taxa
    }
    Conta <|-- ContaCorrente
    Conta <|-- ContaPoupanca
    Conta --> Cliente
```

## Modelagem

Usei herança porque ContaCorrente e ContaPoupanca são uma Conta e repetiriam o mesmo código. Conta é abstrata porque cada tipo calcula o fechamento do mês de um jeito. Já Conta e Cliente usam composição, porque a conta tem um titular, mas não é um cliente.

## Exemplo de uso

```python
ana = Cliente("Ana Souza", "ana@email.com")
conta = ContaCorrente(1, ana, 1000)
conta.depositar(500)
print(conta)
```

## Validações

Os setters com @property não deixam o nome ficar vazio, o e-mail ser inválido (sem @ ou sem ponto depois), o número da conta ser diferente de inteiro positivo, o saldo ficar negativo, a tarifa ser negativa nem a taxa sair do intervalo de 0 a 1. Quando o valor é inválido, é lançado um erro (ValueError ou TypeError) e o objeto não é criado.
