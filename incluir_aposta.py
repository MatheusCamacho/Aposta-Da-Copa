from rich.console import Console
from rich.prompt import Prompt
from db import conectar

console = Console()


def incluir_aposta():
    nome = Prompt.ask("Nome da pessoa")
    selecao = Prompt.ask("Seleção escolhida")

    try:
        valor = float(Prompt.ask("Valor da aposta (mínimo 10)"))
    except ValueError:
        console.print("[red]Valor inválido.[/red]")
        return

    if valor < 10:
        console.print("[red]O valor mínimo da aposta é R$ 10.[/red]")
        return

    conn = conectar()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO apostas (nome, selecao, valor) VALUES (%s, %s, %s)",
        (nome, selecao, valor)
    )

    conn.commit()
    cur.close()
    conn.close()

    console.print("[green]Aposta cadastrada com sucesso.[/green]")
