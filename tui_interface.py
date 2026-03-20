from rich.console import Console
from rich.panel import Panel

console = Console()

def display_msg(role, text):
    color = "cyan" if role == "🤖" else "green"
    console.print(Panel(text, title=role, border_style=color))

def get_input():
    return console.input("[bold yellow]>>> [/]").strip()