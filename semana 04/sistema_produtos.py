def pegar_preco(produto):
    return produto[1]


produtos = []

quantidade = int(input("Quantos produtos voce quer cadastrar? "))

for i in range(quantidade):
    print(f"\nProduto {i + 1}")
    nome = input("Nome: ")
    preco = float(input("Preco: "))
    categoria = input("Categoria: ")
    produtos.append([nome, preco, categoria])

print("\n--- Filtro por preco ---")
tipo_filtro = input("Quer ver produtos acima ou abaixo de um valor? (acima/abaixo): ").lower()
valor_filtro = float(input("Valor: "))

produtos_filtrados = []
for produto in produtos:
    if tipo_filtro == "acima" and produto[1] > valor_filtro:
        produtos_filtrados.append(produto)
    elif tipo_filtro == "abaixo" and produto[1] < valor_filtro:
        produtos_filtrados.append(produto)

crescente = produtos.copy()
crescente.sort(key=pegar_preco)

decrescente = sorted(produtos, key=pegar_preco, reverse=True)

todas_categorias = []
for produto in produtos:
    todas_categorias.append(produto[2])

categorias_unicas = set(todas_categorias)

lista_precos = []
for produto in produtos:
    lista_precos.append(produto[1])

menor_preco = min(lista_precos)
maior_preco = max(lista_precos)
media_precos = sum(lista_precos) / len(lista_precos)

estatisticas = (menor_preco, maior_preco, media_precos)

print("\n" + "=" * 45)
print("          RELATORIO FINAL DE PRODUTOS")
print("=" * 45)

print("\nProdutos cadastrados:")
for produto in produtos:
    print(f"  {produto[0]:<15} R$ {produto[1]:>8.2f}  ({produto[2]})")

print(f"\nProdutos {tipo_filtro} de R$ {valor_filtro:.2f}:")
if len(produtos_filtrados) == 0:
    print("  Nenhum produto encontrado.")
for produto in produtos_filtrados:
    print(f"  {produto[0]:<15} R$ {produto[1]:>8.2f}")

print("\nPreco crescente:")
for produto in crescente:
    print(f"  {produto[0]:<15} R$ {produto[1]:>8.2f}")

print("\nPreco decrescente:")
for produto in decrescente:
    print(f"  {produto[0]:<15} R$ {produto[1]:>8.2f}")

print(f"\nCategorias unicas ({len(categorias_unicas)}): {categorias_unicas}")

print("\nEstatisticas:")
print(f"  Menor preco: R$ {estatisticas[0]:.2f}")
print(f"  Maior preco: R$ {estatisticas[1]:.2f}")
print(f"  Media:       R$ {estatisticas[2]:.2f}")

print("=" * 45)
