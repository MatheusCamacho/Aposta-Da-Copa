from rich.console import Console
from rich.prompt import Prompt
from db import conectar

console = Console()


def alterar_aposta():
    try:
        id_aposta = int(Prompt.ask("Digite o ID da aposta que deseja alterar"))
    except ValueError:
        console.print("[red]ID inválido.[/red]")
        return

    conn = conectar()
    cur = conn.cursor()
    cur.execute("SELECT id, nome, selecao, valor FROM apostas WHERE id = %s", (id_aposta,))
    aposta = cur.fetchone()

    if not aposta:
        console.print("[red]Aposta não encontrada.[/red]")
        cur.close()
        conn.close()
        return

    nome = Prompt.ask("Novo nome", default=aposta[1])
    selecao = Prompt.ask("Nova seleção", default=aposta[2])

    try:
        valor = float(Prompt.ask("Novo valor", default=str(float(aposta[3]))))
    except ValueError:
        console.print("[red]Valor inválido.[/red]")
        cur.close()
        conn.close()
        return

    if valor < 10:
        console.print("[red]O valor mínimo da aposta é R$ 10.[/red]")
        cur.close()
        conn.close()
        return

    cur.execute(
        "UPDATE apostas SET nome = %s, selecao = %s, valor = %s WHERE id = %s",
        (nome, selecao, valor, id_aposta)
    )

    conn.commit()
    cur.close()
    conn.close()

    console.print("[green]Aposta alterada com sucesso.[/green]")
