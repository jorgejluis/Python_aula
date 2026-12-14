#esse código foi construindo com ajuda da IA para ter mais conhecimento sobre como uma ideia pode ser devenvolvida quando se pensa sobre mas não se tem conhecimento técnico 
#suficiente para colocar a mao na massa e fazer do zero

itens = []
valores = []

while True:
    nome = input("Escreva o item: ")
    valor = float(input(f"Escreva o valor de {nome}: "))
    
    # Guarda o nome e o valor nas listas
    itens.append(nome)
    valores.append(valor)
    
    continuar = int(input("Deseja adicionar mais algum item? (1 - Sim / 0 - Não): "))
    if continuar == 0:
        break

# --- IMPRESSÃO DO CUPOM ---
print("""
=============================
        MERCADO CENTRAL
CNPJ: 00.000.000/0001-00
-----------------------------
ITEM                 VALOR""")

for i in range(len(itens)):
    # Formata o valor para ter 2 casas decimais e trocar ponto por vírgula
    valor_formatado = f"{valores[i]:6.2f}".replace(".", ",")
    # :<20 alinha o nome do item à esquerda ocupando 20 espaços
    print(f"{itens[i]:<20} R${valor_formatado}")

total_formatado = f"{sum(valores):6.2f}".replace(".", ",")

print(f"""-----------------------------
TOTAL                R${total_formatado}
=============================
    Pagamento aprovado.
  Obrigado e volte sempre! 
""")
