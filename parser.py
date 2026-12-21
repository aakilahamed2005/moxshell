from logo import console
from tools.download_tool import download_tool

def mkdir_tool(args):
    print("Make directory")

def cp_tool(args):
    print("Copy file or folder")

def mv_tool(args):
    print("Move file or folder")

def echo_tool(args):
    print(" ".join(args))


# Command registry
commands = {
    "download": download_tool,
    "mkdir": mkdir_tool,
    "cp": cp_tool,
    "mv": mv_tool,
    "echo": echo_tool
}


def parser(line):
    line_array = shlex.split(line)

    if not line_array:
        return

    command = line_array[0].lower()
    arguments = line_array[1:]

    # Find the corresponding function
    function = commands.get(command)

    if function:
        function(arguments)
    else:
        console.print(
            f"[blue]command not found:[/blue] [red]{command}[/red]"
        )