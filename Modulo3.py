numero = 1
while numero <= 5:
	print(numero)
	numero = numero + 1
	
total = 0
for n in range(1, 11) :
	total = total + n
	
print("Total:", total)

titulo = input("Digite um titulo (ou sair): ")

while titulo != "sair":
	print("Voce digitou:", titulo )
	titulo = input("Digite um titulo (ou sair): ")
