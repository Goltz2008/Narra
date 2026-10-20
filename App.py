titulo = "O Principe"
autor = "Nicolau Maquiavel"
duracao = 255
hora = duracao / 60
preco = 21.15
preco_com_desconto = preco - (preco * 0.10)

print("Titulo", titulo)
print("Autor", autor)
print("Duracao", duracao)
print("Hora", hora )
print("Preco", preco)
print("Preco com desconto", preco_com_desconto)


if duracao > 300:
	print("Audiobook longo")

else:
	print("Audiobook curto")
	

if preco_com_desconto < 10:
	print("Barato")

elif preco_com_desconto <= 25:
	print("Medio")

else:
	print("Caro")
