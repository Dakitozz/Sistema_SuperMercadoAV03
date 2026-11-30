DO $$
DECLARE
    v_usuario_id INTEGER;
    v_categoria_id INTEGER;
    v_fornecedor_id INTEGER;
    v_cliente_id INTEGER;
    v_funcionario_id INTEGER;

BEGIN

    SELECT id_usuario
    INTO v_usuario_id
    FROM usuario
    ORDER BY id_usuario
    LIMIT 1;

    IF v_usuario_id IS NULL THEN
        RAISE EXCEPTION
        'Cadastre um usuario antes de executar este arquivo.';
    END IF;


    SELECT id_categoria
    INTO v_categoria_id
    FROM categoria
    WHERE nome = 'Alimentos'
      AND id_usuario = v_usuario_id
    LIMIT 1;

    IF v_categoria_id IS NULL THEN

        INSERT INTO categoria (nome, id_usuario)
        VALUES ('Alimentos', v_usuario_id)
        RETURNING id_categoria INTO v_categoria_id;

    END IF;


    SELECT id_fornecedor, id_usuario
    INTO v_fornecedor_id, v_cliente_id
    FROM fornecedor
    WHERE cnpj = '12.345.678/0001-90'
    LIMIT 1;

    IF v_fornecedor_id IS NOT NULL THEN

        IF v_cliente_id <> v_usuario_id THEN
            RAISE EXCEPTION
            'O CNPJ de teste ja pertence a outro usuario.';
        END IF;

    ELSE

        INSERT INTO fornecedor (
            nome,
            telefone,
            email,
            cnpj,
            razao_social,
            id_usuario
        )
        VALUES (
            'Fornecedor Exemplo',
            '82999990000',
            'fornecedor@exemplo.com',
            '12.345.678/0001-90',
            'Fornecedor Exemplo LTDA',
            v_usuario_id
        )
        RETURNING id_fornecedor INTO v_fornecedor_id;

    END IF;


    SELECT id_funcionario
    INTO v_funcionario_id
    FROM funcionario
    WHERE nome = 'Funcionario de Teste'
    LIMIT 1;

    IF v_funcionario_id IS NULL THEN

        INSERT INTO funcionario (
            nome,
            cargo,
            telefone
        )
        VALUES (
            'Funcionario de Teste',
            'Caixa',
            '82999991111'
        )
        RETURNING id_funcionario INTO v_funcionario_id;

    END IF;


    SELECT id_cliente, id_usuario
    INTO v_cliente_id, v_fornecedor_id
    FROM cliente
    WHERE cpf = '123.456.789-00'
    LIMIT 1;

    IF v_cliente_id IS NOT NULL THEN

        IF v_fornecedor_id <> v_usuario_id THEN
            RAISE EXCEPTION
            'O CPF de teste ja pertence a outro usuario.';
        END IF;

    ELSE

        INSERT INTO cliente (
            nome,
            telefone,
            cpf,
            id_usuario
        )
        VALUES (
            'Cliente de Teste',
            '82999992222',
            '123.456.789-00',
            v_usuario_id
        )
        RETURNING id_cliente INTO v_cliente_id;

    END IF;


    IF NOT EXISTS (
        SELECT 1
        FROM produto
        WHERE nome = 'Arroz'
          AND id_usuario = v_usuario_id
    ) THEN

        INSERT INTO produto (
            nome,
            marca,
            preco,
            estoque_max,
            estoque_min,
            estoque_atual,
            id_categoria,
            id_fornecedor,
            id_usuario
        )
        VALUES (
            'Arroz',
            'Tio Joao',
            25.90,
            100,
            10,
            50,
            v_categoria_id,
            v_fornecedor_id,
            v_usuario_id
        );

    END IF;


    IF NOT EXISTS (
        SELECT 1
        FROM produto
        WHERE nome = 'Feijao'
          AND id_usuario = v_usuario_id
    ) THEN

        INSERT INTO produto (
            nome,
            marca,
            preco,
            estoque_max,
            estoque_min,
            estoque_atual,
            id_categoria,
            id_fornecedor,
            id_usuario
        )
        VALUES (
            'Feijao',
            'Kicaldo',
            8.50,
            100,
            10,
            40,
            v_categoria_id,
            v_fornecedor_id,
            v_usuario_id
        );

    END IF;


    RAISE NOTICE 'Dados de teste cadastrados com sucesso!';

END $$;