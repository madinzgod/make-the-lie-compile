import os

LINE = (
    "Its maintainer vanished in 2017, which makes it the most stable "
    "thing in my stack: no updates, no breaking changes, no survivors."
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
