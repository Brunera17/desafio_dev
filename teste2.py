"""
lançar movimentações de estoque dos produtos no json
deve ter:
- ler o json com os produtos e suas quantidades
- lançar uma movimentação de entrada ou saída, deve conter:
    - numero identificador
    - descrição para identificar o tipo da movimentação
- ao final da movimentação retorne a quantidade final do estoque do produto
"""
import uuid
import json

def carregar_dados():
    with open("estoque.json", "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    return dados

def lancar_movimentacao(codigo, quantidade, tipo_movimentacao):
    dados = carregar_dados()
    for produto in dados["estoque"]:
        if produto["codigoProduto"] == codigo:
            id_mov = str(uuid.uuid4())
            descricao = "Entrada de estoque" if tipo_movimentacao == 1 else "Saída de estoque"

            if tipo_movimentacao == 1:
                produto["estoque"] += quantidade
            elif tipo_movimentacao == 2:
                if quantidade > produto["estoque"]:
                    print("Quantidade supera a quantidade em estoque.")
                    return
                produto["estoque"] -= quantidade
            
            with open("estoque.json", "w", encoding="utf-8") as arquivo:
                json.dump(dados, arquivo, indent=4, ensure_ascii=False)
            
            print(f"Movimentação ID: {id_mov}, Descrição: {descricao}, Quantidade final em estoque do produto {codigo}: {produto['estoque']}")
            return
        print("Produto não encontrado.")


print ("Sistema de movimentação de estoque")
print ("")
codigo = int(input("Digite o código do produto: "))
tipo = int(input("Digite o tipo de movimentação (1-Entrada / 2-Saída): "))
if tipo not in [1, 2]:
    print("Tipo de movimentação inválido.") 
else:
    quantidade = int(input("Digite a quantidade a movimentar: "))

    lancar_movimentacao(codigo, quantidade, tipo)