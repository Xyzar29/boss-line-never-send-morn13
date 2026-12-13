import os

# Sharper tail: not just theft, but incompetent theft.
LINE = (
    "At Tuesday's all-hands you called my 11:48pm deck your "
    "'weekend thinking,' my initials still on slide 14 — you didn't "
    "even steal it well enough to rename the file."
)
assert 1 <= len(LINE) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
