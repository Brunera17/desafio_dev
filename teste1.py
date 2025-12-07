"""
Json com os dados para o desafio.
o programa deve:
- ler os dados
- calcular a comissão de cada vendedor
- imprimir o resultado na tela
obs:
    - Vendas abaixo de R$100,00 não gera comissão
    - Vendas abaixo de R$500,00 gera 1% de comissão
    - A partir de R$500,00 gera 5% de comissão
"""

import json

def calcula_comissao(valor):
    if valor < 100:
        return 0
    elif valor < 500:
        return valor * 0.01
    else:
        return valor * 0.05

with open("vendas.json", "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)

comissoes = {}

for venda in dados["vendas"]:
    vendedor = venda["vendedor"]
    valor = venda["valor"]
    comissao = calcula_comissao(valor)
    
    if vendedor not in comissoes:
        comissoes[vendedor] = 0
    
    comissoes[vendedor] += comissao

for vendedor, total in comissoes.items():
    print(f"Vendedor: {vendedor}, Comissão Total: R${total:.2f}")