from rich.console import Console

console = Console()


def log_step(title, content):
    console.print(f"\n[bold green]{title}[/bold green]")
    console.print(content)