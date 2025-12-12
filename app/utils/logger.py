from rich.console import Console
from rich.logging import RichHandler
import logging

console = Console()


def setup_logger(name: str) -> logging.Logger:
    logging.basicConfig(
        level=logging.INFO,
        format="%(message)s",
        handlers=[RichHandler(console=console, rich_tracebacks=True)],
    )
    return logging.getLogger(name)


def log_endpoint_call(method: str, path: str, user_id: str = None):
    """Log endpoint calls with rich formatting"""
    if user_id:
        console.print(f"[bold blue]{method}[/] [green]{path}[/] [dim]user_id={user_id}[/]")
    else:
        console.print(f"[bold blue]{method}[/] [green]{path}[/]")
