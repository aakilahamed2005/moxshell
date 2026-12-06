from rich.console import Console
from rich.text import Text

console = Console()

LOGO = [
    "██   ██  ███████  ██   ██  ███████  ██   ██  ███████  ██       ██",
    "███ ███  ██   ██   ██ ██   ██       ██   ██  ██       ██       ██",
    "██ █ ██  ██   ██    ███    ███████  ███████  █████    ██       ██",
    "██   ██  ██   ██   ██ ██        ██  ██   ██  ██       ██       ██",
    "██   ██  ███████  ██   ██  ███████  ██   ██  ███████  ███████  ███████",
]
SPLIT = 27
ORANGE = "#ff4b0c"  

def show_logo():
    console.print("aakilahamed.me", style=f"bold {ORANGE}")

    # Window too narrow for the big logo? Show a small version instead.
    if console.width < max(len(line) for line in LOGO):
        small = Text()
        small.append("moz", style="bold white")
        small.append("kit", style=f"bold {ORANGE}")
        console.print(small)
        console.print()
        return

    for line in LOGO:
        text = Text()
        text.append(line[:SPLIT], style="white")
        text.append(line[SPLIT:], style=ORANGE)
        console.print(text, no_wrap=True)
    console.print()