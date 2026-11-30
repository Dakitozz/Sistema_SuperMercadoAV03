from conexao import conectar

def cadastrar_fornecedor(usuario_id):
    cnpj = input("CNPJ: ").strip()
    razao_social = input("Razão social: ").strip()
    telefone = input("Telefone: ").strip()

    if not cnpj or not razao_social:
        print("CNPJ e razão social são obrigatórios!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """INSERT INTO fornecedor
                (cnpj, razao_social, telefone, id_usuario)
                VALUES (%s, %s, %s, %s)""",
                (cnpj, razao_social, telefone, usuario_id)
            )

            conexao.commit()
            print("Fornecedor cadastrado!")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao cadastrar fornecedor:", erro)

        finally:
            cursor.close()
            conexao.close()


def listar_fornecedores(usuario_id):
    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """SELECT id_fornecedor, cnpj, razao_social, telefone
                FROM fornecedor
                WHERE id_usuario = %s
                ORDER BY razao_social""",
                (usuario_id,)
            )

            fornecedores = cursor.fetchall()

            if fornecedores:
                for fornecedor in fornecedores:
                    print(fornecedor)
            else:
                print("Nenhum fornecedor cadastrado.")

        except Exception as erro:
            print("Erro ao listar fornecedores:", erro)

        finally:
            cursor.close()
            conexao.close()


def excluir_fornecedor(usuario_id):
    cnpj = input("CNPJ do fornecedor: ").strip()

    if not cnpj:
        print("CNPJ inválido!")
        return

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute(
                """DELETE FROM fornecedor
                WHERE cnpj = %s AND id_usuario = %s""",
                (cnpj, usuario_id)
            )

            conexao.commit()

            if cursor.rowcount:
                print("Fornecedor excluído!")
            else:
                print("Fornecedor não encontrado.")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao excluir fornecedor:", erro)

        finally:
            cursor.close()
            conexao.close()