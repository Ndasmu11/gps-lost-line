import os

LINE = "In 300 feet, turn left, then right, then left again, and at this point I'll be honest, I'm just following you."


def main():
    out = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
