import os

# Final line: battery excuse at 12%, two short sentences.
LINE = "I died at 12%. Spite was fully funded."


def main():
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140
    content = LINE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    print(path)
    print(len(LINE))


if __name__ == "__main__":
    main()
