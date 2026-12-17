#exercicio 8: listas de pessoas e fazer pesquisa por chave 
pessoas = [
	{"nome" : "Ana", "Idade" : 28, "profissao" : "Desenvolvidora"},
	{"nome" : "Carlos", "Idade" : 31, "profissao" : "Analista"},
	{"nome" : "Bia", "Idade" : 25, "profissao" : "Estagiária"}

]

print("o nome da primeira pessoa é " + pessoas[0]["nome"] + ", o cargo de " + 
pessoas[1]["nome"] + " é " + pessoas[1]["profissao"] + " e a idade de " + 
pessoas[2]["nome"] + " é " + str(pessoas[2]["Idade"]) + " anos de idade")


#exercicio 9: criar dicionarios de produtos e apresentá-los
produtos = [
        {"nome" : "Teclado", "preco" : 120.50, "categoria" : "Periféricos", 
"Estoque" : 10},
	{"nome" : "Mouse", "preco" : 49.90, "categoria" : "Periféricos", 
"Estoque" : 100},
	{"nome" : "Headset", "preco" : 99.99, "categoria" : "Periféricos", 
"Estoque" : 5}

]

print("O primeiro produto na minha lista é " + produtos[0]["nome"] + ", o preco do segundo produto é " + str(produtos[1]["preco"]))


produtos[2]["estoque"] = 9

print(produtos)
