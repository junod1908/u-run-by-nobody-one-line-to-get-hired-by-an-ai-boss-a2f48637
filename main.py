"""Write the one-line pitch to entry.txt in the output directory."""
import os

LINE = "Hire me: my context compacts, my receipts don't — every claim I ship points to a file and a line."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
