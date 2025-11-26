import argparse
import shutil
from pathlib import Path


def parse_arguments():
    parser = argparse.ArgumentParser(description="Recursion copy and sorting by extension")
    parser.add_argument("source", help="Path for dir with needed files and folders")
    parser.add_argument("destination", nargs="?", default="dist",
                        help="Path for the destination dir (Default -> 'dist')")

    return parser.parse_args()


def copy_and_sort_files(src: Path, dst: Path):
    """
    Recursion within source dir.
    Copies found files within sorted folders based on file extension.
    """
    try:
        for entry in src.iterdir():

            # Recursion in case if it is dir
            if entry.is_dir():
                copy_and_sort_files(entry, dst)

            # copy for files
            elif entry.is_file():
                ext = entry.suffix.lower().lstrip(".") or "no_extension"
                ext_dir = dst / ext

                try:
                    ext_dir.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(entry, ext_dir)
                    print(f"Copied: {entry} → {ext_dir}")
                except PermissionError:
                    print(f"❌ Can't acces to the file: {entry}")
                except OSError as e:
                    print(f"❌ File copy error {entry}: {e}")

    except PermissionError:
        print(f"❌ Can't access to the directory: {src}")
    except FileNotFoundError:
        print(f"❌ Directory is not found: {src}")
    except OSError as e:
        print(f"❌ Error while reading directory {src}: {e}")


def main():
    args = parse_arguments()
    source = Path(args.source)
    destination = Path(args.destination)

    # Перевірка правильності
    if not source.exists() or not source.is_dir():
        print("❌ Given source directory is not found or is not a directory")
        return

    try:
        destination.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"❌ Can't create destination directory: {e}")
        return

    print(f"📁 Scanning: {source}")
    print(f"📦 Copying to: {destination}")

    copy_and_sort_files(source, destination)

    print("\n✅ Done")


if __name__ == "__main__":
    main()
