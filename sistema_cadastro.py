cadastros = []

while True: # fica rodando ate eu mandar sair.

    print("\n===== sistema de cadastro")
    print("1 - cadastro de pessoas")
    print("2 - ver cadastro")    # mostra a opcao para para o usuario.
    print("3 - sair")
    print("4 - remover cadastro")

    opcao = input("escolha: ") # guarda o que o usaurio digitou.

    if opcao == "1":  # se escolher essas opcaoes entra no cadastro.

        nome = input("nome: ")
        idade = int(input("idade: ")) ## converte para numeros
        cpf = input("cpf: ")

        pessoa = {
            "nome": nome,
            "idade": idade, # organiza os dados em dicionario.
            "cpf": cpf
        }

        cadastros.append(pessoa)  # salva essa pessoa na lista.
        print("cadastrado com sucesso!")

    elif opcao == "2": # se escolher 2, mostrar lista.
        print("\nlista de cadastro:")

        if not cadastros:  ## se nao tem ninguem no cadastro
            print("nenhum cadastro ainda")
        else:
            for i, p in enumerate(cadastros): # para cada pessoa na lista

                print(f"{i} - {p['nome']} - {p['idade']} anos | cpf: {p['cpf']}") ## mostra os dados.

    elif opcao == "3":
        print("saindo")
        break  # encerra o sistema

    elif opcao == "4": # entra na remocao.
        print("\n==== remover cadastro")

        if not cadastros:
            print("nenhum cadastro para remover")
        else:
            for i, p in enumerate(cadastros):
                print(f"{i} - {p['nome']}")


            try: # tenta executar
                indice = int(input("digite o numero que deseja remover: "))  # usauario escolhe quem apagar.

                if 0 <= indice < len(cadastros): # verifica se o numero existe.
                    removido = cadastros[indice]
                    del cadastros[indice] # remove da lista.
                    print(f"{removido['nome']} removido com sucesso!")
                else:
                    print("indice invalido!")

            except ValueError: # se digitar errado (letra), nao quebra.
                print("digite um numero valido")

    else:
        print("opcao invalida!")

        
        
