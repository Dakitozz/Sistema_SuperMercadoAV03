CREATE TABLE item_venda (
    id_venda INTEGER NOT NULL REFERENCES venda(id_venda),
    id_produto INTEGER NOT NULL REFERENCES produto(id_produto),
    quantidade INTEGER NOT NULL CHECK (quantidade > 0),
    PRIMARY KEY (id_venda, id_produto)
);