from usuarios import cadastrar_usuario, fazer_login
from produtos import (
    cadastrar_produto,
    listar_produtos,
    pesquisar_produto,
    atualizar_produto,
    excluir_produto
)
from categorias import (
    cadastrar_categoria,
    listar_categorias,
    excluir_categoria
)
from fornecedores import (
    cadastrar_fornecedor,
    listar_fornecedores,
    excluir_fornecedor
)
from clientes import (
    cadastrar_cliente,
    listar_clientes,
    pesquisar_cliente
)
from vendas import cadastrar_venda, listar_vendas


def menu_principal():
    while True:
        print("\n===== SISTEMA SUPERMERCADO =====")
        print("1 - Fazer login")
        print("2 - Cadastrar usuário")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            usuario_id = fazer_login()

            if usuario_id:
                menu_sistema(usuario_id)

        elif opcao == "2":
            cadastrar_usuario()

        elif opcao == "3":
            print("Encerrando sistema...")
            break

        else:
            print("Opção inválida!")


def menu_sistema(usuario_id):
    while True:
        print("\n===== MENU PRINCIPAL =====")
        print("1 - Produtos")
        print("2 - Categorias")
        print("3 - Fornecedores")
        print("4 - Clientes")
        print("5 - Vendas")
        print("6 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            menu_produtos(usuario_id)

        elif opcao == "2":
            menu_categorias(usuario_id)

        elif opcao == "3":
            menu_fornecedores(usuario_id)

        elif opcao == "4":
            menu_clientes(usuario_id)

        elif opcao == "5":
            menu_vendas(usuario_id)

        elif opcao == "6":
            print("Saindo da conta...")
            break

        else:
            print("Opção inválida!")


def menu_produtos(usuario_id):
    while True:
        print("\n===== PRODUTOS =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Pesquisar")
        print("4 - Atualizar")
        print("5 - Excluir")
        print("6 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_produto(usuario_id)
        elif opcao == "2":
            listar_produtos(usuario_id)
        elif opcao == "3":
            pesquisar_produto(usuario_id)
        elif opcao == "4":
            atualizar_produto(usuario_id)
        elif opcao == "5":
            excluir_produto(usuario_id)
        elif opcao == "6":
            break
        else:
            print("Opção inválida!")


def menu_categorias(usuario_id):
    while True:
        print("\n===== CATEGORIAS =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Excluir")
        print("4 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_categoria(usuario_id)
        elif opcao == "2":
            listar_categorias(usuario_id)
        elif opcao == "3":
            excluir_categoria(usuario_id)
        elif opcao == "4":
            break
        else:
            print("Opção inválida!")


def menu_fornecedores(usuario_id):
    while True:
        print("\n===== FORNECEDORES =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Excluir")
        print("4 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_fornecedor(usuario_id)
        elif opcao == "2":
            listar_fornecedores(usuario_id)
        elif opcao == "3":
            excluir_fornecedor(usuario_id)
        elif opcao == "4":
            break
        else:
            print("Opção inválida!")


def menu_clientes(usuario_id):
    while True:
        print("\n===== CLIENTES =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Pesquisar")
        print("4 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_cliente(usuario_id)
        elif opcao == "2":
            listar_clientes(usuario_id)
        elif opcao == "3":
            pesquisar_cliente(usuario_id)
        elif opcao == "4":
            break
        else:
            print("Opção inválida!")


def menu_vendas(usuario_id):
    while True:
        print("\n===== VENDAS =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Voltar")

        opcao = input("Opção: ")

        if opcao == "1":
            cadastrar_venda(usuario_id)
        elif opcao == "2":
            listar_vendas(usuario_id)
        elif opcao == "3":
            break
        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu_principal()