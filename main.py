#!/usr/bin/env python3
import os

TEXT = "Read your message, drafted the entire response in my head, and my brain happily filed it away as sent."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    content = TEXT + chr(10)
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Invalid content")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
    print(path)
    print(len(content))

if __name__ == "__main__":
    main()
