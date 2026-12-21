import os
import shutil
import sys

from generate_page import generate_pages_recursive

STATIC_DIR = "./static"
PUBLIC_DIR = "./docs"
CONTENT_DIR = "./content"
TEMPLATE_PATH = "./template.html"


def main() -> None:
    """Usage: python main.py [basepath]"""

    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    print("Copying files to public directory ...")
    copy_all_files(STATIC_DIR, PUBLIC_DIR, confirm=False)

    print("Generating pages ...")
    generate_pages_recursive(CONTENT_DIR, TEMPLATE_PATH, PUBLIC_DIR, basepath)


def copy_all_files(src_dir: str, dest_dir: str, confirm: bool = False) -> None:
    """Recursively copy all files from src_dir to dest_dir."""

    # Check we have a source directory
    if not os.path.isdir(src_dir):
        raise ValueError(f"Source directory '{src_dir}' does not exist.")

    # Remove the destination directory if it exists
    if os.path.exists(dest_dir):
        if not os.path.isdir(dest_dir):
            raise ValueError(f"Destination '{dest_dir}' exists and is not a directory.")

        full_path = os.path.abspath(dest_dir)
        if confirm:
            if not confirm_directory_removal(full_path):
                exit(1)

        shutil.rmtree(full_path)

    copy_files(src_dir, dest_dir)


def confirm_directory_removal(dir_path: str) -> bool:
    """Verify that the specified directory should be removed."""
    print(f"Remove entire directory '{dir_path}' (Yes/No)?")
    response = input()
    return response == "Yes"


def copy_files(src_dir: str, dest_dir: str) -> None:
    # Check we have a source directory
    if not os.path.isdir(src_dir):
        raise ValueError(f"Source directory '{src_dir}' does not exist.")

    os.makedirs(dest_dir, exist_ok=True)

    # Verify the destination directory exists
    if not os.path.exists(dest_dir):
        raise ValueError(f"Destination directory '{dest_dir}' does not exist.")

    # Copy directory contents
    for entry in os.listdir(src_dir):
        src_path = os.path.join(src_dir, entry)
        dest_path = os.path.join(dest_dir, entry)

        # Can't handle links, so skip them
        if os.path.islink(src_path):
            continue

        elif os.path.isfile(src_path):
            print(f"Copying file '{src_path}' to '{dest_path}'")
            shutil.copy2(src_path, dest_path, follow_symlinks=False)
        elif os.path.isdir(src_path):
            copy_files(src_path, dest_path)


if __name__ == "__main__":
    main()
