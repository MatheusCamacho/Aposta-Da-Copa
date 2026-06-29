from rich.console import Console
from rich.table import Table
from db import conectar

console = Console()


def listar_apostas():
    conn = conectar()
    cur = conn.cursor()
    cur.execute("SELECT id, nome, selecao, valor FROM apostas ORDER BY nome")
    apostas = cur.fetchall()
    cur.close()
    conn.close()

    if not apostas:
        console.print("[yellow]Nenhuma aposta cadastrada.[/yellow]")
        return

    tabela = Table(title="Lista de Apostas")
    tabela.add_column("ID")
    tabela.add_column("Nome")
    tabela.add_column("Seleção")
    tabela.add_column("Valor")

    for aposta in apostas:
        tabela.add_row(str(aposta[0]), aposta[1], aposta[2], f"R$ {float(aposta[3]):.2f}")

    console.print(tabela)
