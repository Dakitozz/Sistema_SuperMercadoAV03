from conexao import conectar

conexao = conectar()

if conexao:
    print("Conexão com PostgreSQL realizada!")

    cursor = conexao.cursor()

    cursor.execute("SELECT * FROM usuario")

    print("Banco de dados acessado com sucesso!")

    cursor.close()
    conexao.close()