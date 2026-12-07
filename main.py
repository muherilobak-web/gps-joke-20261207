# One-line GPS joke entry for make.fun.
# The GPS unit calmly admits it is lost too, in the same cheerful
# navigation voice it uses for every other announcement.
import os
import stat

JOKE = "You have arrived. I have no idea where, but I stand by it."

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
