import os

LINE = (
    "node_modules is 2.3GB and still lonely, so I'm getting it a "
    "roommate — plus its 400 emotional-support dependencies."
)

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
