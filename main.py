from Metodos import Gerenciar  

def menu():
    gerenciador = Gerenciar()

    while True:
        print("++++ MENU ++++")
        print("1. Adicionar")
        print("2. Listar")
        print("3. Atualizar")
        print("4. Eliminar")
        print("5. Sair")

        op = input("Escolha a opcao: ")

        if op == "1":
            gerenciador.adicionar()
        elif op == "2":
            gerenciador.listar()
        elif op == "3":
            gerenciador.atualizar()
        elif op == "4":
            gerenciador.eliminar_Livro()
        elif op == "5":
            print("Saindo...")
            break
        else:
            print("Opcao invalida!\n")

if __name__ == "__main__":
    menu()
