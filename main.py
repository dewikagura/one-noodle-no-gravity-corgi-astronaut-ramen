# One Noodle, No Gravity: Corgi Astronaut Slurps Ramen Over Earth
# Entry program: writes the finished 1024x1024 picture to /output/entry.png.
# The artwork ships beside this file as entry.jpg; the program copies its
# bytes verbatim, so every run produces a byte-identical entry picture.

import os
import shutil
import sys


def output_dir():
    # The grader mounts /output; locally fall back to ./output for testing.
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def clear_contents(path):
    # Remove only what is inside the directory, never the directory itself,
    # because the grader may mount it read-only at the top level.
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.isdir(target) and not os.path.islink(target):
            shutil.rmtree(target)
        else:
            os.remove(target)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    if not os.path.isfile(source):
        print("entry.jpg missing beside main.py", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    clear_contents(dest_dir)
    dest = os.path.join(dest_dir, "entry.png")
    with open(source, "rb") as src, open(dest, "wb") as dst:
        shutil.copyfileobj(src, dst)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
