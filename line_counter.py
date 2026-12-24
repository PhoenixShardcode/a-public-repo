from pathlib import Path
import sys


def count_and_search(file_path: Path, keyword: str = "") -> None:

  match_count = 0
    total_lines = 0
    needle = keyword.lower()

    with file_path.open("r", encoding="utf-8", errors="replace") as file:
        for line_num, line in enumerate(file, start=1):
            total_lines += 1
            if needle and needle in line.lower():
                match_count += 1
                print(f"{line_num}: {line.rstrip()}")

    print(f"\nTotal lines: {total_lines}")
    if needle:
        print(f"Matching lines for '{keyword}': {match_count}")


def main() -> None:
    raw_name = sys.argv[1] if len(sys.argv) > 1 else input("Enter file name: ").strip()
    if not raw_name:
        print("No file name provided.", file=sys.stderr)
        sys.exit(1)

    file_path = Path(raw_name).expanduser()

    try:
        if not file_path.exists():
            print(f"File not found: {file_path}", file=sys.stderr)
            sys.exit(1)
        if file_path.is_dir():
            print(f"Expected a file, got a directory: {file_path}", file=sys.stderr)
            sys.exit(1)

        keyword = (
            sys.argv[2]
            if len(sys.argv) > 2
            else input("Enter a word to search (or press Enter to skip): ").strip()
        )
        count_and_search(file_path, keyword)

    except PermissionError:
        print(f"Permission denied: {file_path}", file=sys.stderr)
        sys.exit(1)
    except OSError as exc:
        print(f"Error reading file: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
