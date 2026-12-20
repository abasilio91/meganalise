
CREATE TABLE IF NOT EXISTS sorteio (
    id_sorteio INTEGER PRIMARY KEY AUTOINCREMENT,
    data_sorteio DATETIME,
    numero1 INTEGER,
    numero2 INTEGER,
    numero3 INTEGER,
    numero4 INTEGER,
    numero5 INTEGER,
    numero6 INTEGER,
    sorteio_concatenado VARCHAR(20),
    indicador_vencedor CHAR(1),
    valor_premio DECIMAL(15, 2)
);