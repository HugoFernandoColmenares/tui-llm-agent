import json
from llm_client import LMStudioClient
from code_executor import CodeExecutor
from agent import LLMAgent
import tui_interface as ui
from rich.live import Live
from rich.markdown import Markdown

def load_config():
    with open("config.json", "r") as f:
        return json.load(f)

def main():
    try:
        config = load_config()
        
        # Inyección de dependencias
        client = LMStudioClient(config)
        executor = CodeExecutor(config["code_executor"])
        agent = LLMAgent(client, executor)

        ui.console.print("[bold magenta]TUI LLM Agent Ready![/bold magenta] (Escribe 'salir' para terminar)")

        while True:
            user_input = ui.get_input()

            # Dentro del bucle while True de main.py:

            with ui.console.status("[bold blue]Procesando...", spinner="dots"):
                # Si es un comando de código, se ejecuta normal
                if user_input.startswith("!python"):
                    with ui.console.status("[bold blue]Ejecutando..."):
                        response = agent.handle_input(user_input)
                        ui.display_msg("🤖", response)
                else:
                    full_response = ""
                    # Creamos un objeto Live para que Rich renderice el Markdown sobre la marcha
                    with Live(Markdown(""), console=ui.console, refresh_per_second=10) as live:
                        for chunk in client.generate_stream(user_input):
                            full_response += chunk
                            # Actualizamos el contenido con el Markdown acumulado
                            live.update(Markdown(full_response))

    except Exception as e:
        ui.console.print(f"[bold red]Error fatal: {e}[/bold red]")

if __name__ == "__main__":
    main()