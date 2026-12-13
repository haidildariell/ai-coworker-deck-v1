"""AI coworker one-liner entry."""

LINE = "My AI coworker brought a 40-slide deck to stand-up, then presented slide 39 to the coffee machine."


def write_best_effort(path, text):
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


OUTPUT_PATHS = ("/output/entry.txt", "entry.txt")


def main():
    print(LINE)
    for path in OUTPUT_PATHS:
        write_best_effort(path, LINE)


if __name__ == "__main__":
    main()
