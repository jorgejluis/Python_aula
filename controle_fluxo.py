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

