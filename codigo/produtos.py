from conexao import conectar

def escolher_categoria(cursor, usuario_id):
    cursor.execute(
        """SELECT id_categoria, nome
        FROM categoria
        WHERE id_usuario = %s
        ORDER BY nome""",
        (usuario_id,)
    )

    categorias = cursor.fetchall()

    if not categorias:
        print("Nenhuma categoria cadastrada! Cadastre uma categoria antes de cadastrar produtos.")
        return None

    print("\n--- Categorias disponíveis ---")
    for id_categoria, nome in categorias:
        print(f"{id_categoria} - {nome}")

    ids_validos = {categoria[0] for categoria in categorias}

    while True:
        try:
            escolha = int(input("ID da categoria (0 para cancelar): "))
        except ValueError:
            print("Digite um número válido!")
            continue

        if escolha == 0:
            return None

        if escolha in ids_validos:
            return escolha

        print("Categoria não encontrada! Escolha um ID da lista.")


def escolher_fornecedor(cursor, usuario_id):
    cursor.execute(
        """SELECT id_fornecedor, razao_social, cnpj
        FROM fornecedor
        WHERE id_usuario = %s
        ORDER BY razao_social""",
        (usuario_id,)
    )

    fornecedores = cursor.fetchall()

    if not fornecedores:
        print("Nenhum fornecedor cadastrado! Cadastre um fornecedor antes de cadastrar produtos.")
        return None

    print("\n--- Fornecedores disponíveis ---")
    for id_fornecedor, razao_social, cnpj in fornecedores:
        print(f"{id_fornecedor} - {razao_social} (CNPJ: {cnpj})")

    ids_validos = {fornecedor[0] for fornecedor in fornecedores}

    while True:
        try:
            escolha = int(input("ID do fornecedor (0 para cancelar): "))
        except ValueError:
            print("Digite um número válido!")
            continue

        if escolha == 0:
            return None

        if escolha in ids_validos:
            return escolha

        print("Fornecedor não encontrado! Escolha um ID da lista.")


def cadastrar_produto(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            id_categoria = escolher_categoria(cursor, usuario_id)

            if id_categoria is None:
                print("Cadastro de produto cancelado.")
                return

            id_fornecedor = escolher_fornecedor(cursor, usuario_id)

            if id_fornecedor is None:
                print("Cadastro de produto cancelado.")
                return

            print("\n--- Dados do produto ---")
            nome = input("Nome do produto: ").strip()
            marca = input("Marca: ").strip()

            if not nome:
                print("O nome do produto é obrigatório!")
                return

            try:
                preco = float(input("Preço: ").replace(",", "."))
                estoque = int(input("Quantidade em estoque: "))
            except ValueError:
                print("Digite valores numéricos válidos!")
                return

            if preco < 0 or estoque < 0:
                print("Preço e estoque não podem ser negativos!")
                return

            cursor.execute(
                """INSERT INTO produto
                (nome, marca, preco, estoque_atual,
                 id_categoria, id_fornecedor, id_usuario)
                VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (nome, marca, preco, estoque,
                 id_categoria, id_fornecedor, usuario_id)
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
                """SELECT p.id_produto, p.nome, p.marca, p.preco,
                          p.estoque_atual,
                          COALESCE(c.nome, 'Sem categoria'),
                          COALESCE(f.razao_social, 'Sem fornecedor')
                FROM produto p
                LEFT JOIN categoria c
                    ON p.id_categoria = c.id_categoria
                LEFT JOIN fornecedor f
                    ON p.id_fornecedor = f.id_fornecedor
                WHERE p.id_usuario = %s
                ORDER BY p.nome""",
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
                    print(f"Categoria: {produto[5]}")
                    print(f"Fornecedor: {produto[6]}")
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
