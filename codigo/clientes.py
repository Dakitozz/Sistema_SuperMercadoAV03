from conexao import conectar

def cadastrar_cliente():
    nome = input("Nome do cliente: ").strip()
    cpf = input("CPF: ").strip()
    telefone = input("Telefone: ").strip()

    if not nome:
        print("O nome do cliente é obrigatório!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """INSERT INTO cliente
                (nome, cpf, telefone)
                VALUES (%s, %s, %s)""",
                (nome, cpf or None, telefone)
            )

            conexao.commit()
            print("Cliente cadastrado!")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao cadastrar cliente:", erro)

        finally:
            cursor.close()
            conexao.close()


def listar_clientes():
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_cliente, nome, cpf, telefone
                FROM cliente
                ORDER BY nome"""
            )

            clientes = cursor.fetchall()

            if clientes:
                for cliente in clientes:
                    print(cliente)
            else:
                print("Nenhum cliente cadastrado.")

        except Exception as erro:
            print("Erro ao listar clientes:", erro)

        finally:
            cursor.close()
            conexao.close()


def pesquisar_cliente():
    nome = input("Nome do cliente: ").strip()

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_cliente, nome, cpf, telefone
                FROM cliente
                WHERE nome ILIKE %s
                ORDER BY nome""",
                (f"%{nome}%",)
            )

            clientes = cursor.fetchall()

            if clientes:
                for cliente in clientes:
                    print(cliente)
            else:
                print("Cliente não encontrado.")

        except Exception as erro:
            print("Erro ao pesquisar cliente:", erro)

        finally:
            cursor.close()
            conexao.close()
