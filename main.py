import os

LINE = (
    "The elf on the shelf saw me eyeing it: "
    "'Eat the evidence, or I report us both to Santa.'"
)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
