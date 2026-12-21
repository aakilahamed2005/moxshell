from logo import show_logo, console
from parser import parser
from help import help_msg
from pathlib import Path
import os
import platform
import json


with open('config.json', 'r', encoding='utf-8') as file:
    ORANGE=json.load(file)['THEME']['ORANGE']

def main():
    show_logo()

    console.print("[+] Type [italic]help[/] to see commands.\n", style=ORANGE)

    while True:
        try:
            terminal_msg = f"moxshell:/$ "
            line = input(terminal_msg).strip()

        except (KeyboardInterrupt, EOFError):
            print("\nbye byee!! 🦊")
            break

        if line == "exit":
            console.print("[red bold]bye byee!![/red bold] 🦊")
            break
        elif line == "help":
            help_msg()

        elif line == "clear" or line == "cls":
            console.clear()
            show_logo()
        elif line:
            parser(line)

if __name__ == "__main__":
    root = Path.cwd()
    folder = root / "home"

    if folder.exists() and folder.is_dir():
        pass
    else:
        folder.mkdir()

    with open("config.json", "r") as file:
        config = json.load(file)

    system_info = config["system_info"]
    system_info["os"] = platform.system()
    
    
    with open("config.json", "w") as file:
        json.dump(config, file, indent=4)

    main()