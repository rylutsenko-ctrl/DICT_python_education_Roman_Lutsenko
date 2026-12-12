formatters = ("plain", "bold", "italic", "header", "link", "inline-code", "ordered-list", "unordered-list", "new-line", "line-break")
result = ""

while True:
    cmd = input("Choose a formatter: ")
    if cmd == "!done":
        with open("output.md", "w", encoding="utf-8") as f:
            f.write(result)
        break
    elif cmd == "!help":
        print("Available formatters: plain bold italic header link inline-code ordered-list unordered-list new-line")
        print("Special commands: !help !done")
    elif cmd not in formatters:
        print("Unknown formatting type or command")
    elif cmd == "plain":
        result += input("Text: ")
        print(result)
    elif cmd == "bold":
        result += f"**{input('Text: ')}**"
        print(result)
    elif cmd == "italic":
        result += f"*{input('Text: ')}*"
        print(result)
    elif cmd == "inline-code":
        result += f"`{input('Text: ')}`"
        print(result)
    elif cmd in ("new-line", "line-break"):
        result += "\n"
        print(result)
    elif cmd == "header":
        level = int(input("Level: "))
        if not 1 <= level <= 6:
            print("The level should be within the range of 1 to 6")
            continue
        text = input("Text: ")
        if result and not result.endswith("\n"):
            result += "\n"
        result += f"{'#' * level} {text}\n"
        print(result)
    elif cmd == "link":
        label = input("Label: ")
        url = input("URL: ")
        result += f"[{label}]({url})"
        print(result)
    elif cmd in ("ordered-list", "unordered-list"):
        while True:
            rows = int(input("Number of rows: "))
            if rows <= 0:
                print("The number of rows should be greater than zero")
                continue
            break
        for i in range(1, rows + 1):
            row_text = input(f"Row #{i}: ")
            prefix = f"{i}. " if cmd == "ordered-list" else "* "
            result += f"{prefix}{row_text}\n"
        print(result)
