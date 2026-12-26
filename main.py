"""The Funniest One-Line Excuse Your Toaster Gave entry printer."""
import os

def main():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(entry_path, encoding="utf-8") as f:
        text = f.read().strip()
    if not text:
        raise ValueError("entry.txt is empty")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as out:
        out.write(text)

    print(text)


if __name__ == "__main__":
    main()
