from conexao import conectar

def cadastrar_cliente(usuario_id):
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
                (nome, cpf, telefone, id_usuario)
                VALUES (%s, %s, %s, %s)""",
                (nome, cpf or None, telefone, usuario_id)
            )

            conexao.commit()
            print("Cliente cadastrado!")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao cadastrar cliente:", erro)

        finally:
            cursor.close()
            conexao.close()


def listar_clientes(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_cliente, nome, cpf, telefone
                FROM cliente
                WHERE id_usuario = %s
                ORDER BY nome""",
                (usuario_id,)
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


def pesquisar_cliente(usuario_id):
    nome = input("Nome do cliente: ").strip()

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_cliente, nome, cpf, telefone
                FROM cliente
                WHERE id_usuario = %s AND nome ILIKE %s
                ORDER BY nome""",
                (usuario_id, f"%{nome}%")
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