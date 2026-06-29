from rich.console import Console
from rich.prompt import Prompt

from criar_tabela import criar_tabela
from incluir_aposta import incluir_aposta
from listar_apostas import listar_apostas
from alterar_aposta import alterar_aposta
from excluir_aposta import excluir_aposta
from simular_resultado import simular_resultado

console = Console()


def menu():
    while True:
        console.print("\n[bold cyan]=== APOSTAS DA COPA 2026 ===[/bold cyan]")
        console.print("1 - Incluir aposta")
        console.print("2 - Listar apostas")
        console.print("3 - Alterar aposta")
        console.print("4 - Excluir aposta")
        console.print("5 - Simular resultado")
        console.print("0 - Sair")

        opcao = Prompt.ask("Escolha uma opção", choices=["1", "2", "3", "4", "5", "0"])

        if opcao == "1":
            incluir_aposta()
        elif opcao == "2":
            listar_apostas()
        elif opcao == "3":
            alterar_aposta()
        elif opcao == "4":
            excluir_aposta()
        elif opcao == "5":
            simular_resultado()
        elif opcao == "0":
            console.print("Saindo do programa...")
            break


if __name__ == "__main__":
    criar_tabela()
    menu()
