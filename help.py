from rich.table import Table
from logo import console
from rich.text import Text
import json

with open('config.json', 'r', encoding='utf-8') as file:
    ORANGE=json.load(file)['THEME']['ORANGE']



COMMANDS={
    "help": "Show this help message",
    "clear": "Clear the screen",
    "exit": "Close moxshell",
    "download":"download applications",
}


def help_msg():
    table = Table(title="\nMOXSHELL commands", title_style=f"bold {ORANGE}",
                  show_header=True, header_style="bold")
    table.add_column("Command", style=ORANGE)
    table.add_column("What it does", style="white")

    for name, description in COMMANDS.items():
        table.add_row(name, description)

    console.print(table)
    console.print()