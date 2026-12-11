import os

# Gate: entry must be exactly one line, 1-200 characters (this entry: 166),
# written to entry.txt with no trailing newline.
ENTRY = (
    "It works on my machine — because my machine still has the .env from "
    "March, the cache from Tuesday, and nobody has clicked Submit twice "
    "at 9:04 in front of the client."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
