import os

ENTRY = "Gorgeous sunsets, but the built-in narrator replays one awkward 2017 handshake at 03:17 nightly with full director's commentary, ★★★☆☆"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
