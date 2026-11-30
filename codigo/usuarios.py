import bcrypt
from conexao import conectar

def cadastrar_usuario():
    nome = input("Nome: ")
    email = input("Email: ")
    senha = input("Senha: ")

    senha_hash = bcrypt.hashpw(
        senha.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                INSERT INTO usuario (nome, email, senha_hash) 
                VALUES (%s, %s, %s)
            """, (nome, email, senha_hash))

            conexao.commit()
            print("Usuário cadastrado!")

        except Exception as erro:
            conexao.rollback()
            print("Erro ao cadastrar:", erro)

        finally:
            cursor.close()
            conexao.close()


def fazer_login():
    email = input("Email: ")
    senha = input("Senha: ")

    conexao = conectar()

    if conexao:
        cursor = conexao.cursor()

        try:
            cursor.execute("""
                SELECT id_usuario, nome, senha_hash 
                FROM usuario 
                WHERE email = %s
                """, (email,))

            usuario = cursor.fetchone()

            if usuario and bcrypt.checkpw(
                senha.encode("utf-8"),
                usuario[2].encode("utf-8")
            ):
                print("Login realizado!")
                return usuario[0]

            else:
                print("Email ou senha incorretos.")
                return None

        except Exception as erro:
            print("Erro no login:", erro)
            return None

        finally:
            cursor.close()
            conexao.close()

    return None
