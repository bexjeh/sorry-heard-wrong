import os

LINE = "Sorry, I heard 'remind me to stretch' as 'remind me to snitch.' I've told HR everything."


def main():
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
