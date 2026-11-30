import psycopg2

def conectar():
    try:
        conexao = psycopg2.connect(
            host="localhost",
            database="supermercado",
            user="postgres",
            password="senha",
            port="5432"
        )

        return conexao

    except Exception as erro:
        print("Erro ao conectar ao banco:", erro)
        return None
