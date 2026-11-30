from conexao import conectar

def cadastrar_produto(usuario_id):
    nome = input("Nome do produto: ")
    marca = input("Marca: ")

    try:
        preco = float(input("Preço: ").replace(",", "."))
        estoque = int(input("Quantidade em estoque: "))

        if preco < 0 or estoque < 0:
            print("Preço e estoque não podem ser negativos!")
            return

    except ValueError:
        print("Digite valores numéricos válidos!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """INSERT INTO produto
                (nome, marca, preco, estoque_atual, id_usuario)
                VALUES (%s, %s, %s, %s, %s)""",
                (nome, marca, preco, estoque, usuario_id)
            )

            conexao.commit()
            print("Produto cadastrado!")

        except Exception as erro:
            conexao.rollback()
            print("Erro:", erro)

        finally:
            cursor.close()
            conexao.close()

def listar_produtos(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_produto, nome, marca, preco, estoque_atual
                FROM produto
                WHERE id_usuario = %s
                ORDER BY nome""",
                (usuario_id,)
            )

            produtos = cursor.fetchall()

            if produtos:
                for produto in produtos:
                    print("------------------------------")
                    print(f"ID: {produto[0]}")
                    print(f"Nome: {produto[1]}")
                    print(f"Marca: {produto[2]}")
                    print(f"Preço: R$ {produto[3]:.2f}")
                    print(f"Estoque: {produto[4]}")
                    print("------------------------------")
            else:
                print("Nenhum produto cadastrado.")

        except Exception as erro:
            print("Erro ao listar produtos:", erro)

        finally:
            cursor.close()
            conexao.close()

def pesquisar_produto(usuario_id):
    nome = input("Nome para pesquisar: ")

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_produto, nome, marca, preco, estoque_atual
                FROM produto
                WHERE id_usuario = %s AND nome ILIKE %s
                ORDER BY nome""",
                (usuario_id, f"%{nome}%")
            )

            produtos = cursor.fetchall()

            if produtos:
                for produto in produtos:
                    print(produto)
            else:
                print("Produto não encontrado.")

        except Exception as erro:
            print("Erro na pesquisa:", erro)

        finally:
            cursor.close()
            conexao.close()


def atualizar_produto(usuario_id):
    listar_produtos(usuario_id)

    try:
        id_produto = int(input("ID do produto: "))
        nome = input("Novo nome: ")
        preco = float(input("Novo preço: ").replace(",", "."))
        estoque = int(input("Novo estoque: "))

        if preco < 0 or estoque < 0:
            print("Preço e estoque não podem ser negativos!")
            return

    except ValueError:
        print("Valor inválido!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """UPDATE produto
                SET nome = %s, preco = %s, estoque_atual = %s
                WHERE id_produto = %s AND id_usuario = %s""",
                (nome, preco, estoque, id_produto, usuario_id)
            )

            conexao.commit()

            if cursor.rowcount:
                print("Produto atualizado!")
            else:
                print("Produto não encontrado.")

        except Exception as erro:
            conexao.rollback()
            print("Erro:", erro)

        finally:
            cursor.close()
            conexao.close()


def excluir_produto(usuario_id):
    try:
        id_produto = int(input("ID do produto: "))
    except ValueError:
        print("ID inválido!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """DELETE FROM produto
                WHERE id_produto = %s AND id_usuario = %s""",
                (id_produto, usuario_id)
            )

            conexao.commit()

            if cursor.rowcount:
                print("Produto excluído!")
            else:
                print("Produto não encontrado.")

        except Exception as erro:
            conexao.rollback()
            print("Erro:", erro)

        finally:
            cursor.close()
            conexao.close()
