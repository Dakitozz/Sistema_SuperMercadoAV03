from conexao import conectar

def cadastrar_venda(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            id_cliente = int(input("ID do cliente: "))
            id_funcionario = int(input("ID do funcionário: "))

            cursor.execute("""
                SELECT id_cliente
                FROM cliente
                WHERE id_cliente = %s AND id_usuario = %s
            """, (id_cliente, usuario_id))

            if not cursor.fetchone():
                print("Cliente não encontrado!")
                return

            cursor.execute("""
                SELECT id_funcionario
                FROM funcionario
                WHERE id_funcionario = %s
            """, (id_funcionario,))

            if not cursor.fetchone():
                print("Funcionário não encontrado!")
                return

            itens = []
            valor_total = 0

            while True:
                id_produto = int(input("ID do produto (0 para finalizar): "))

                if id_produto == 0:
                    break

                quantidade = int(input("Quantidade: "))

                if quantidade <= 0:
                    print("Quantidade inválida!")
                    continue

                cursor.execute("""
                    SELECT preco, estoque_atual
                    FROM produto
                    WHERE id_produto = %s AND id_usuario = %s
                    FOR UPDATE
                """, (id_produto, usuario_id))

                produto = cursor.fetchone()

                if not produto:
                    print("Produto não encontrado!")
                    continue

                preco, estoque = produto

                if quantidade > estoque:
                    print("Estoque insuficiente!")
                    continue

                itens.append((id_produto, quantidade, preco))
                valor_total += preco * quantidade

            if not itens:
                print("Venda cancelada: nenhum produto informado.")
                return

            cursor.execute("""
                INSERT INTO venda
                (id_cliente, id_funcionario, valor_total, id_usuario)
                VALUES (%s, %s, %s, %s)
                RETURNING id_venda
            """, (id_cliente, id_funcionario, valor_total, usuario_id))

            id_venda = cursor.fetchone()[0]

            for id_produto, quantidade, preco in itens:
                cursor.execute("""
                    INSERT INTO item_venda
                    (id_venda, id_produto, quantidade)
                    VALUES (%s, %s, %s)
                """, (id_venda, id_produto, quantidade))

                cursor.execute("""
                    UPDATE produto
                    SET estoque_atual = estoque_atual - %s
                    WHERE id_produto = %s AND id_usuario = %s
                """, (quantidade, id_produto, usuario_id))

            conexao.commit()

            print("Venda registrada!")
            print("Número da venda:", id_venda)
            print(f"Valor total: R$ {valor_total:.2f}")

        except ValueError:
            conexao.rollback()
            print("Dados inválidos!")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao registrar venda:", erro)

        finally:
            cursor.close()
            conexao.close()

def listar_vendas(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                SELECT venda.id_venda, cliente.nome,
                       funcionario.nome, venda.valor_total
                FROM venda
                INNER JOIN cliente
                    ON venda.id_cliente = cliente.id_cliente
                INNER JOIN funcionario
                    ON venda.id_funcionario = funcionario.id_funcionario
                WHERE venda.id_usuario = %s
                ORDER BY venda.id_venda DESC
            """, (usuario_id,))

            vendas = cursor.fetchall()

            if vendas:
                for venda in vendas:
                    print("------------------------------")
                    print(f"Número da venda: {venda[0]}")
                    print(f"Cliente: {venda[1]}")
                    print(f"Funcionário: {venda[2]}")
                    print(f"Valor total: R$ {venda[3]:.2f}")
                    print("------------------------------")
            else:
                print("Nenhuma venda cadastrada.")

        except Exception as erro:
            print("Erro ao listar vendas:", erro)

        finally:
            cursor.close()
            conexao.close()