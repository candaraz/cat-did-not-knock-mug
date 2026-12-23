import os
import shutil

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
output_path = os.path.join(output_dir, "entry.png")
entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    os.makedirs(output_dir, exist_ok=True)
    shutil.copyfile(entry_path, output_path)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()