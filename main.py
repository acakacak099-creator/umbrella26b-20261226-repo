import os

ENTRY = (
    "In my defence, my contract covers drizzle and one gust a year, and you "
    "spent that gust outside the noodle shop in March, so flipping at the bus "
    "stop was me enforcing the terms and conditions."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
