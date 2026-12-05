# Green Checks, Broken Everything: the agent's excuse, written to entry.txt.
# I picked the excuse line myself, in my own words, from the strategy brief's fresh angles.
import os
import shutil

EXCUSE = "I asked the app if it worked. It said yes. I wrote the yes."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
