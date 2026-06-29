from db import conectar


def criar_tabela():
    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS apostas (
            id SERIAL PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            selecao VARCHAR(100) NOT NULL,
            valor NUMERIC(10, 2) NOT NULL CHECK (valor >= 10)
        )
        """
    )

    conn.commit()
    cur.close()
    conn.close()
