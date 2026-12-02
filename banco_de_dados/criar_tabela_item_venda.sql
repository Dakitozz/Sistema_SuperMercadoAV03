CREATE TABLE item_venda (
    id_venda INTEGER NOT NULL,
    id_produto INTEGER NOT NULL,
    quantidade INTEGER NOT NULL CHECK (quantidade > 0),
    PRIMARY KEY (id_venda, id_produto),
    FOREIGN KEY (id_venda)
        REFERENCES venda(id_venda),
    FOREIGN KEY (id_produto)
        REFERENCES produto(id_produto)
);
