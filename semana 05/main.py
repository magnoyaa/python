import csv
import re
import sys
from datetime import datetime


class FormatoInvalidoError(Exception):
    pass


class IdadeInvalidaError(Exception):
    pass


def validar_email(email):
    padrao = r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$"
    if not re.match(padrao, email):
        raise FormatoInvalidoError(f"email invalido: {email}")


def validar_cpf(cpf):
    padrao = r"^\d{3}\.\d{3}\.\d{3}-\d{2}$"
    if not re.match(padrao, cpf):
        raise FormatoInvalidoError(f"cpf invalido: {cpf}")


def validar_telefone(telefone):
    padrao = r"^\(\d{2}\)\s?9?\d{4}-\d{4}$"
    if not re.match(padrao, telefone):
        raise FormatoInvalidoError(f"telefone invalido: {telefone}")


def validar_data(data):
    padrao = r"^\d{2}/\d{2}/\d{4}$"
    if not re.match(padrao, data):
        raise FormatoInvalidoError(f"data invalida: {data}")
    nascimento = datetime.strptime(data, "%d/%m/%Y")
    hoje = datetime.now()
    idade = hoje.year - nascimento.year
    if (hoje.month, hoje.day) < (nascimento.month, nascimento.day):
        idade -= 1
    if idade < 0 or idade > 120:
        raise IdadeInvalidaError(f"idade invalida: {idade} anos")
    return idade


def ler_arquivo(caminho):
    registros = []
    try:
        with open(caminho, encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                registros.append(linha)
    except FileNotFoundError:
        print(f"Erro: o arquivo '{caminho}' nao foi encontrado")
        return None
    else:
        print(f"{len(registros)} registros lidos de '{caminho}'")
        return registros
    finally:
        print("Leitura finalizada")


def processar(registros):
    validos = []
    invalidos = []
    for numero, registro in enumerate(registros, start=2):
        try:
            nome = registro["nome"]
            validar_email(registro["email"])
            validar_cpf(registro["cpf"])
            validar_telefone(registro["telefone"])
            idade = validar_data(registro["data_nascimento"])
        except KeyError as erro:
            print(f"Erro: coluna {erro} nao existe no arquivo")
            return None, None
        except FormatoInvalidoError as erro:
            invalidos.append((numero, nome, str(erro)))
        except IdadeInvalidaError as erro:
            invalidos.append((numero, nome, str(erro)))
        except ValueError as erro:
            invalidos.append((numero, nome, f"valor invalido: {erro}"))
        else:
            validos.append((numero, nome, idade))
    return validos, invalidos


def gerar_relatorio(validos, invalidos):
    total = len(validos) + len(invalidos)
    if total > 0:
        taxa = len(validos) / total * 100
    else:
        taxa = 0
    linhas = []
    linhas.append("=" * 55)
    linhas.append(f"{'RELATORIO DE ANALISE DE DADOS':^55}")
    linhas.append("=" * 55)
    linhas.append("")
    linhas.append("REGISTROS VALIDOS")
    linhas.append("-" * 55)
    for numero, nome, idade in validos:
        linhas.append(f"linha {numero:<3} | {nome:<20} | {idade} anos")
    linhas.append("")
    linhas.append("REGISTROS INVALIDOS")
    linhas.append("-" * 55)
    for numero, nome, motivo in invalidos:
        linhas.append(f"linha {numero:<3} | {nome:<20} | {motivo}")
    linhas.append("")
    linhas.append("ESTATISTICAS")
    linhas.append("-" * 55)
    linhas.append(f"Total de registros : {total}")
    linhas.append(f"Validos            : {len(validos)}")
    linhas.append(f"Invalidos          : {len(invalidos)}")
    linhas.append(f"Taxa de aprovacao  : {taxa:.1f}%")
    linhas.append("=" * 55)
    return "\n".join(linhas)


def main():
    if len(sys.argv) > 1:
        caminho = sys.argv[1]
    else:
        caminho = "dados.csv"

    registros = ler_arquivo(caminho)
    if registros is None:
        return

    validos, invalidos = processar(registros)
    if validos is None:
        return

    relatorio = gerar_relatorio(validos, invalidos)
    print()
    print(relatorio)

    with open("relatorio.txt", "w", encoding="utf-8") as saida:
        saida.write(relatorio)
    print("\nRelatorio salvo em relatorio.txt")


main()
