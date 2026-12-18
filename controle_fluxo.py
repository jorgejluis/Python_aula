#exercicio 1: monitoramento de temperatura
print("___________________Monitoramento de temperatura_________________________")
temperatura = int(input("Qual a temperatura atual(apenas numeros): "))

if temperatura >= 80:
	print("ALERTA: temperatura elevada! " + str(temperatura) + " °C")
else:
	print("temperatura normal! " + str(temperatura) + " °C")
	
print("___________________Monitorametno continuo de temperatura_______________________")

#exercicio 2: monitoramento continuo de temperatura
temperatura2 = int(input("Qual a temperatura atual da máquina(apenas numeros): "))

while temperatura2 < 80:
	print("Monitorando o equipamento... " + str(temperatura2) + " °C")
	temperatura2 = temperatura2 + 5
	
print("ALERTA: Temperatura elevanda! " + str(temperatura2) + " °C")



print("______________________Verificacao de Sensores_________________________")

sensores = ["Sensor 01", "Sensor 02", "Sensor 03", "Sensor 04"]

for nome in sensores: 
	print("Verificando " + nome)
print("________________________________")
sensores.append("Sensor 05")
sensores.append("Sensor 06")
sensores.append("Sensor 07")

for nome in sensores:
	print("Verificando " + nome)


print("_______________identificacao de sensores de situacao de alerta____________")
sensores2 = [
	{"nome" : "Sensor 01", "temperatura": 25},
	{"nome" : "Sensor 02", "temperatura": 31},
	{"nome" : "Sensor 03", "temperatura": 24},
	{"nome" : "Sensor 04", "temperatura": 35}
]

sensores2.append(
        {"nome" : "Sensor 05", "temperatura": 30}
)

sensores2.append(
        {"nome" : "Sensor 06", "temperatura": 12}
)


for sensor in sensores2:
	if sensor["temperatura"] > 30:
		print(sensor["nome"] + " - ALERTA! - " + str(sensor["temperatura"]) + "°C")
	else:	
		print(sensor["nome"] + " - OK! - " + str(sensor["temperatura"]) + "°C")



