titulo1 = "O Principe"
autor1 = "Nicolau Maquiavel"
duracao1 = 255
preco1 = 21.15

titulo2 = "As Cronicas de Narnia: O Leao, a Feiticeira, e o Guarda-Roupa"
autor2 = "C. S. Lewis"
duracao2 = 296
preco2 = 43.14

titulo3 = "Sombra e Ossos"
autor3 = "Leigh Bardugo"
duracao3 = 576
preco3 = 50.00

titulo4 = "Harry Potter e o Cálice de Fogo"
autor4 = "J. K. Rowling"
duracao4 = 1417
preco4 = 86.33

titulo5 = "O Menino do Pijama Listrado"
autor5 = "John Boyne"
duracao5 = 276
preco5 = 23.47

horas1 = duracao1 / 60
desconto1 = preco1 - (preco1 * 0.10)

horas2 = duracao2 / 60
desconto2 = preco2 - (preco2 * 0.10)

horas3 = duracao3 / 60
desconto3 = preco3 - (preco3 * 0.10)

horas4 = duracao4 / 60
desconto4 = preco4 - (preco4  * 0.10)

horas5 = duracao5 / 60
desconto5 = preco5 - (preco5 * 0.10)

print("Titulo", titulo1)
print("Autor", autor1)
print("Duracao", duracao1)
print("Preco", preco1)

print("Titulo", titulo2)
print("Autor", autor2)
print("Duracao", duracao2)
print("Preco", preco2)

print("Titulo", titulo3)
print("Autor", autor3)
print("Duracao", duracao3)
print("Preco", preco3)

print("Titulo", titulo4)
print("Autor", autor4)
print("Duracao", duracao4)
print("Preco", preco4)

print("Titulo", titulo5)
print("Autor", autor5)
print("Duracao", duracao5)
print("Preco", preco5)

print("Horas", horas1)
print("Desconto", desconto1)

print("Horas", horas2)
print("Desconto", desconto2)

print("Horas", horas3)
print("Desconto", desconto3)

print("Horas", horas4)
print("Desconto", desconto4)

print("Horas", horas5)
print("Desconto", desconto5)

if duracao1 > 300:
    print("Audiobook longo")
else:
    print("Audiobook curto")
    
if duracao2 > 300:
    print("Audiobook longo")
else:
    print("Audiobook curto")
    
if duracao3 > 300:
    print("Audiobook longo")
else:
    print("Audiobook curto")

if duracao4 > 300:
    print("Audiobook longo")
else:
    print("Audiobook curto")

if duracao5 > 300:
    print("Audiobook longo")
else:
    print("Audiobook curto")

if desconto1 < 10:
    print("Barato")
elif desconto1 <= 25:
    print("Medio")
else:
    print("Caro")

if desconto2 < 10:
    print("Barato")
elif desconto2 <= 25:
    print("Medio")
else:
    print("Caro")

if desconto3 < 10:
    print("Barato")
elif desconto3 <= 25:
    print("Medio")
else:
    print("Caro")

if desconto4 < 10:
    print("Barato")
elif desconto4 <= 25:
    print("Medio")
else:
    print("Caro")

if desconto5 < 10:
    print("Barato")
elif desconto5 <= 25:
    print("Medio")
else:
    print("Caro")
