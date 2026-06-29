from rich.console import Console
from rich.prompt import Prompt
from db import conectar

console = Console()


def excluir_aposta():
    try:
        id_aposta = int(Prompt.ask("Digite o ID da aposta que deseja excluir"))
    except ValueError:
        console.print("[red]ID inválido.[/red]")
        return

    conn = conectar()
    cur = conn.cursor()
    cur.execute("SELECT id FROM apostas WHERE id = %s", (id_aposta,))
    aposta = cur.fetchone()

    if not aposta:
        console.print("[red]Aposta não encontrada.[/red]")
        cur.close()
        conn.close()
        return

    cur.execute("DELETE FROM apostas WHERE id = %s", (id_aposta,))
    conn.commit()
    cur.close()
    conn.close()

    console.print("[green]Aposta excluída com sucesso.[/green]")
