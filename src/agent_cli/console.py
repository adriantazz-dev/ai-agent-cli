from rich.console import Console
from rich.panel import Panel


console = Console()


def show_answer(answer: str, model: str) -> None:
    console.print(Panel(answer, title="Agent Response", subtitle=f"Model: {model}"))


def show_error(message: str) -> None:
    console.print(f"[red]Error:[/red] {message}")
