"""
A partir de um valor e de uma data de vencimento:
    - calcular o valor dos juros na data de hoje
    - o valor de juros é de 2,5% ao dia.
"""
from datetime import datetime

valor = float(input("Digite o valor da dívida: R$"))
data_vencimento = input("Digite a data de vencimento (DD/MM/AAAA): ")

def calcular_juros(valor, dias_atraso):
    hoje = datetime.now().date()
    
    vencimento = datetime.strptime(data_vencimento, "%d/%m/%Y").date()
    
    dias_atraso = (hoje - vencimento).days
    
    if dias_atraso <= 0:
        print("Não há juros, a data de vencimento ainda não passou.")
        return
    
    taxa_juros_diaria = 0.025
    juros = valor * taxa_juros_diaria * dias_atraso
    
    valor_final = valor + juros
    
    return juros, valor_final

juros, valor_final = calcular_juros(valor, data_vencimento)

print(f"Juros acumulado (2,5% ao dia): R$ {juros:.2f}")
print(f"Valor final atualizado: R$ {valor_final:.2f}")