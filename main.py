import os

JOKE = "Sorry I'm late - my smart speaker filed a noise complaint about me being awake, and I'm waiting for the hearing."

def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

def write_entry(text):
    out = output_dir()
    os.makedirs(out, mode=0o755, exist_ok=True)
    os.chmod(out, 0o755)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)

def main():
    write_entry(JOKE)

if __name__ == "__main__":
    main()
