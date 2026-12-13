import os

ENTRY = "You asked for ownership, then edited 'Hi' to 'Hello' in my email and called that leadership."
assert 1 <= len(ENTRY) <= 200


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
