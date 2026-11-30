
# LISTA DE DICIONARIOS
audiobooks = [
    {
        "titulo": "O Principe",
        "autor": "Nicolau Maquiavel",
        "duracao": 255,
        "preco": 21.15
    },
    {
        "titulo": "As Cronicas de Narnia: O Leao, a Feiticeira, e o Guarda-Roupa",
        "autor": "C. S. Lewis",
        "duracao": 296,
        "preco": 43.14
    },
    {
        "titulo": "Sombra e Ossos",
        "autor": "Leigh Bardugo",
        "duracao": 576,
        "preco": 50.00
    },
    {
        "titulo": "Harry Potter e o Calice de Fogo",
        "autor": "J. K. Rowling",
        "duracao": 1417,
        "preco": 86.33
    },
    {
        "titulo": "O Menino do Pijama Listrado",
        "autor": "John Boyne",
        "duracao": 276,
        "preco": 23.47
    }
]

# LISTA AUXILIAR
campos = ["titulo", "autor", "duracao", "preco"]


# CADASTRAR
def cadastrar():
    titulo = input("Titulo: ")
    autor = input("Autor: ")

    try:
        duracao = int(input("Duracao em minutos: "))
        preco = float(input("Valor do livro: "))

        if duracao <= 0 or preco < 0:
            print("Valores invalidos")
            return

        # DICIONARIO
        audiobook = {
            "titulo": titulo,
            "autor": autor,
            "duracao": duracao,
            "preco": preco
        }

        # ADICIONANDO DICIONARIO A LISTA
        audiobooks.append(audiobook)

        print("Audiobook cadastrado com sucesso!")

    except ValueError:
        print("Digite valores numericos validos")


# LISTAR
def listar():
    if len(audiobooks) == 0:
        print("Nenhum audiobook cadastrado")
        return

    for i, audiobook in enumerate(audiobooks):
        horas = audiobook["duracao"] / 60
        desconto = audiobook["preco"] * 0.90

        print("\nEspaco", i + 1)
        print("Titulo:", audiobook["titulo"])
        print("Autor:", audiobook["autor"])
        print("Duracao:", audiobook["duracao"], "minutos")
        print("Horas:", round(horas, 2))
        print("Preco: R$", audiobook["preco"])
        print("Preco com desconto: R$", round(desconto, 2))

        if audiobook["duracao"] > 300:
            print("Audiobook longo")
        else:
            print("Audiobook curto")

        if desconto < 10:
            print("Classificacao: Barato")
        elif desconto <= 25:
            print("Classificacao: Medio")
        else:
            print("Classificacao: Caro")


# ATUALIZAR
def atualizar():
    try:
        numero = int(input("Qual espaco atualizar? "))

        if numero < 1 or numero > len(audiobooks):
            print("Espaco inexistente")
            return

        audiobook = audiobooks[numero - 1]

        titulo = input("Novo titulo: ")
        autor = input("Novo autor: ")
        duracao = int(input("Nova duracao em minutos: "))
        preco = float(input("Novo valor: "))

        if duracao <= 0 or preco < 0:
            print("Valores invalidos")
            return

        audiobook["titulo"] = titulo
        audiobook["autor"] = autor
        audiobook["duracao"] = duracao
        audiobook["preco"] = preco

        print("Audiobook atualizado com sucesso!")

    except ValueError:
        print("Digite valores numericos validos")


# EXCLUIR
def excluir():
    try:
        numero = int(input("Qual espaco excluir? "))

        if numero < 1 or numero > len(audiobooks):
            print("Espaco inexistente")
            return

        audiobooks.pop(numero - 1)

        print("Audiobook excluido com sucesso!")

    except ValueError:
        print("Digite um numero valido")


# MENU PRINCIPAL
def menu():
    opcao = ""

    while opcao != "0":

        print("\n===== SISTEMA DE AUDIOBOOKS =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            cadastrar()

        elif opcao == "2":
            listar()

        elif opcao == "3":
            atualizar()

        elif opcao == "4":
            excluir()

        elif opcao == "0":
            print("Sistema encerrado!")

        else:
            print("Opcao invalida")


# EXECUCAO DO PROGRAMA
menu()
