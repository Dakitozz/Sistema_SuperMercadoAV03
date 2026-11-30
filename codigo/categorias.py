from conexao import conectar

def cadastrar_categoria(usuario_id):
    nome = input("Nome da categoria: ").strip()

    if not nome:
        print("O nome da categoria não pode ficar vazio!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                INSERT INTO categoria (nome, id_usuario)
                VALUES (%s, %s)
            """, (nome, usuario_id))

            conexao.commit()
            print("Categoria cadastrada!")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao cadastrar categoria:", erro)

        finally:
            cursor.close()
            conexao.close()


def listar_categorias(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                SELECT id_categoria, nome
                FROM categoria
                WHERE id_usuario = %s
                ORDER BY nome
            """, (usuario_id,))

            categorias = cursor.fetchall()

            if categorias:
                for categoria in categorias:
                    print(categoria)
            else:
                print("Nenhuma categoria cadastrada.")

        except Exception as erro:
            print("Erro ao listar categorias:", erro)

        finally:
            cursor.close()
            conexao.close()


def excluir_categoria(usuario_id):
    try:
        id_categoria = int(input("ID da categoria: "))
    except ValueError:
        print("ID inválido!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                DELETE FROM categoria
                WHERE id_categoria = %s AND id_usuario = %s
            """, (id_categoria, usuario_id))

            conexao.commit()

            if cursor.rowcount:
                print("Categoria excluída!")
            else:
                print("Categoria não encontrada.")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao excluir categoria:", erro)

        finally:
            cursor.close()
            conexao.close()