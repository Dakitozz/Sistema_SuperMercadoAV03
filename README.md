# Código em python e banco de dados postgres de um supermercado
Para testar o funcionamento do banco de dados, vá na pasta [banco_de_dados](https://github.com/Dakitozz/Sistema_SuperMercadoAV03/tree/main/banco_de_dados) e crie as tabelas seguindo a ordem abaixo:
1. criar_tabela_usuário.sql
2. criar_tabela_funcionario.sql
3. criar_tabela_cliente.sql
4. criar_tabela_fornecedor.sql
5. criar_tabela_categoria.sql
6. criar_tabela_produto.sql
7. criar_tabela_venda.sql
8. criar_tabela_item_venda.sql

_A ordem indicada respeita as relações entre as tabelas e garante o pleno funcionamento._

O arquivo vem sem a pasta **venv**, no seu vscode use `python -m venv venv` para criar o ambiente virtual que vai comunicar o código com o banco de dados.
Para ativar o ambiente sem janelas "venv\Scripts\activate".

Para instalar as bibliotecas, digite no terminal: `pip instalar psycopg2-binário bcrypt`
Após confira se foram instaladas utilizando `pip list`para listar todos os pacotes instalados 
