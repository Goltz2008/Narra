# so Deus sabe o quanto isso aqui me deu dor de cabeca

titulo1 = ""
autor1 = ""
duracao1 = 0
preco1 = 0

titulo2 = ""
autor2 = ""
duracao2 = 0
preco2 = 0

titulo3 = ""
autor3 = ""
duracao3 = 0
preco3 = 0

titulo4 = ""
autor4 = ""
duracao4 = 0
preco4 = 0

titulo5 = ""
autor5 = ""
duracao5 = 0
preco5 = 0

opcao = input("1-Cadastrar 2-Listar 3-Atualizar 4-Excluir 0-Sair: ")

while opcao != "0":
    if opcao == "1":
        if titulo1 == "":
            titulo1 = input("Titulo: ")
            autor1 = input("Autor: ")
            duracao1 = int(input("Duracao em minutos: "))
            preco1 = float(input("Valor do livro: "))
            print("Salvo no espaco 1")
        elif titulo2 == "":
            titulo2 = input("Titulo: ")
            autor2 = input("Autor: ")
            duracao2 = int(input("Duracao em minutos: "))
            preco2 = float(input("Valor do livro: "))
            print("Salvo no espaco 2")
        elif titulo3 == "":
            titulo3 = input("Titulo: ")
            autor3 = input("Autor: ")
            duracao3 = int(input("Duracao em minutos: "))
            preco3 = float(input("Valor do livro: "))
            print("Salvo no espaco 3")
        elif titulo4 == "":
            titulo4 = input("Titulo: ")
            autor4 = input("Autor: ")
            duracao4 = int(input("Duracao em minutos: "))
            preco4 = float(input("Valor do livro: "))
            print("Salvo no espaco 4")
        elif titulo5 == "":
            titulo5 = input("Titulo: ")
            autor5 = input("Autor: ")
            duracao5 = int(input("Duracao em minutos: "))
            preco5 = float(input("Valor do livro: "))
            print("Salvo no espaco 5")
        else:
            print("Catalogo cheio")

    elif opcao == "2":
        total = 0

        if titulo1 != "":
            print("Espaco 1")
            print("Titulo:", titulo1)
            print("Autor:", autor1)
            print("Duracao:", duracao1)
            print("Preco:", preco1)
            total = total + 1

        if titulo2 != "":
            print("Espaco 2")
            print("Titulo:", titulo2)
            print("Autor:", autor2)
            print("Duracao:", duracao2)
            print("Preco:", preco2)
            total = total + 1

        if titulo3 != "":
            print("Espaco 3")
            print("Titulo:", titulo3)
            print("Autor:", autor3)
            print("Duracao:", duracao3)
            print("Preco:", preco3)
            total = total + 1

        if titulo4 != "":
            print("Espaco 4")
            print("Titulo:", titulo4)
            print("Autor:", autor4)
            print("Duracao:", duracao4)
            print("Preco:", preco4)
            total = total + 1

        if titulo5 != "":
            print("Espaco 5")
            print("Titulo:", titulo5)
            print("Autor:", autor5)
            print("Duracao:", duracao5)
            print("Preco:", preco5)
            total = total + 1

        if total == 0:
            print("Nenhum audiobook cadastrado")

    elif opcao == "3":
        numero = input("Qual espaco atualizar (1-5)? ")

        if numero == "1":
            if titulo1 != "":
                titulo1 = input("Novo titulo: ")
                autor1 = input("Novo autor: ")
                duracao1 = int(input("Nova duracao em minutos: "))
                preco1 = float(input("Novo valor: "))
                print("Espaco 1 atualizado")
            else:
                print("Espaco 1 esta vazio")
                
        elif numero == "2":
            if titulo2 != "":
                titulo2 = input("Novo titulo: ")
                autor2 = input("Novo autor: ")
                duracao2 = int(input("Nova duracao em minutos: "))
                preco2 = float(input("Novo valor: "))
                print("Espaco 2 atualizado")
            else:
                print("Espaco 2 esta vazio")
        elif numero == "3":
            if titulo3 != "":
                titulo3 = input("Novo titulo: ")
                autor3 = input("Novo autor: ")
                duracao3 = int(input("Nova duracao em minutos: "))
                preco3 = float(input("Novo valor: "))
                print("Espaco 3 atualizado")
            else:
                print("Espaco 3 esta vazio")
        elif numero == "4":
            if titulo4 != "":
                titulo4 = input("Novo titulo: ")
                autor4 = input("Novo autor: ")
                duracao4 = int(input("Nova duracao em minutos: "))
                preco4 = float(input("Novo valor: "))
                print("Espaco 4 atualizado")
            else:
                print("Espaco 4 esta vazio")
        elif numero == "5":
            if titulo5 != "":
                titulo5 = input("Novo titulo: ")
                autor5 = input("Novo autor: ")
                duracao5 = int(input("Nova duracao em minutos: "))
                preco5 = float(input("Novo valor: "))
                print("Espaco 5 atualizado")
            else:
                print("Espaco 5 esta vazio")
        else:
            print("Numero invalido")	
                
    elif opcao == "4":
        numero = input("Qual espaco excluir (1-5)? ")

        if numero == "1":
            titulo1 = ""
            autor1 = ""
            duracao1 = 0
            preco1 = 0
            print("Espaco 1 excluido")
        elif numero == "2":
            titulo2 = ""
            autor2 = ""
            duracao2 = 0
            preco2 = 0
            print("Espaco 2 excluido")
        elif numero == "3":
            titulo3 = ""
            autor3 = ""
            duracao3 = 0
            preco3 = 0
            print("Espaco 3 excluido")
        elif numero == "4":
            titulo4 = ""
            autor4 = ""
            duracao4 = 0
            preco4 = 0
            print("Espaco 4 excluido")
        elif numero == "5":
            titulo5 = ""
            autor5 = ""
            duracao5 = 0
            preco5 = 0
            print("Espaco 5 excluido")
        else:
            print("Numero invalido")
    else:
        print("Opcao invalida")
    opcao = input("1-Cadastrar 2-Listar 3-Atualizar 4-Excluir 0-Sair: ")
