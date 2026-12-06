from logo import show_logo, console

def main():
    show_logo()

    console.print("Type [bold]help[/] to see commands.\n")

    while True:
        try:
            line = input("moxshell://$ ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nbye byee!! 🦊")
            break

        if line == "exit":
            print("bye byee!! 🦊")
            break
        elif line == "clear":
            console.clear()
            show_logo()
        elif line:
            console.print(f"command not found: {line}")

if __name__ == "__main__":
    main()