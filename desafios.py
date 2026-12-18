print("_______________Monitoramento de equipamentos____________")

equipamentos = [
	{"nome":"Equipamento 01", "temperatura_atual": 25},
	{"nome":"Equipamento 02", "temperatura_atual": 32},
	{"nome":"Equipamento 03", "temperatura_atual": 28},
	{"nome":"Equipamento 04", "temperatura_atual": 35}
]

def monitorar(): #criar uma funcao para monitorar os equipamentos
	for equipamento in equipamentos:
		if equipamento["temperatura_atual"] <= 30:
			print(str(equipamento["nome"]) + " - NORMAL")
		else:
			 print(str(equipamento["nome"]) + " - ALERTA")

#imprimir a primeira lista
print("\nMONITORAMENTO INICIAL:")
monitorar()


#adicionando novos dicionarios\equipamentos a lista inicial

equipamentos.append({"nome":"Equipamento 05", "temperatura_atual": 22})

equipamentos.append({"nome":"Equipamento 06", "temperatura_atual": 40})

#atualizando temperatura do equipamento 2
equipamentos[1]["temperatura_atual"] = 24

#segunda impressao depois das alteracoes

print("\nMONITORAMENTO ATUALIZADO: ")
monitorar()



print("CENTRAL DE MONITORAMENTO: ")

equipamentos2 = [
        {"nome":"Servidor 01", "temperatura2": 25, "umidade": 50},
	{"nome":"Servidor 02", "temperatura2": 32, "umidade": 55},
	{"nome":"Servidor 03", "temperatura2": 27, "umidade": 75},
	{"nome":"Servidor 04", "temperatura2": 28, "umidade": 60}
]

def monitoramento():
	for equipamento2 in equipamentos2:
		if equipamento2["temperatura2"] > 30 or equipamento2["umidade"] > 70:
			print(equipamento2["nome"] + " - ALERTA")
		else:
			print(equipamento2["nome"] + " - NORMAL")


monitoramento()



equipamentos2.append({"nome":"Servidor 05", "temperatura2": 35, "umidade": 80})


print("CENTRAL DE MONITORAMENTO ATUALIZADO: ")

monitoramento()


