from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table
from db import conectar

console = Console()


def simular_resultado():
    selecao_campea = Prompt.ask("Digite o nome da seleção campeã")

    conn = conectar()
    cur = conn.cursor()

    cur.execute("SELECT nome, selecao, valor FROM apostas")
    todas_apostas = cur.fetchall()

    if not todas_apostas:
        console.print("[yellow]Não existem apostas cadastradas.[/yellow]")
        cur.close()
        conn.close()
        return

    total_apostado = sum(float(aposta[2]) for aposta in todas_apostas)

    cur.execute(
        "SELECT nome, selecao, valor FROM apostas WHERE LOWER(selecao) = LOWER(%s)",
        (selecao_campea,)
    )
    vencedores = cur.fetchall()

    cur.close()
    conn.close()

    if not vencedores:
        console.print(f"[yellow]Ninguém apostou em {selecao_campea}.[/yellow]")
        return

    total_vencedores = sum(float(vencedor[2]) for vencedor in vencedores)

    tabela = Table(title=f"Vencedores - {selecao_campea}")
    tabela.add_column("Nome")
    tabela.add_column("Seleção")
    tabela.add_column("Valor Apostado")
    tabela.add_column("Valor a Receber")

    for vencedor in vencedores:
        valor_apostado = float(vencedor[2])
        valor_receber = (valor_apostado / total_vencedores) * total_apostado
        tabela.add_row(
            vencedor[0],
            vencedor[1],
            f"R$ {valor_apostado:.2f}",
            f"R$ {valor_receber:.2f}"
        )

    console.print(tabela)
    console.print(f"\nTotal apostado por todos: [bold]R$ {total_apostado:.2f}[/bold]")
    console.print(f"Total apostado nos vencedores: [bold]R$ {total_vencedores:.2f}[/bold]")
