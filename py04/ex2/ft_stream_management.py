#!/usr/bin/env python3
import sys


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        try:
            print(f"Accessing file {sys.argv[1]!r}")
            fd = open(sys.argv[1], "r")
            try:
                content = fd.read()
            finally:
                fd.close()
            display = content.removesuffix("\n")
            print(f"---\n\n{display}\n\n---")
            print(f"File {sys.argv[1]!r} closed.")
        except Exception as error:
            print("[STDERR]",
                  f"Error opening or reading file {sys.argv[1]!r}: {error}",
                  file=sys.stderr)
            return

        try:
            transformed = content.replace("\n", "#\n")
            if content and not content.endswith("\n"):
                transformed += "#"

            preview = transformed.removesuffix("\n")
            print("\nTransform data:")
            print(f"---\n\n{preview}\n\n---")
            print("Enter new file name (or empty):", end=' ')
            sys.stdout.flush()
            dest = sys.stdin.readline().removesuffix("\n")
            if dest == "":
                print("Not saving data.")
                return

            print(f"Saving data to {dest!r}")
            dest_fd = open(dest, "w")
            try:
                dest_fd.write(transformed)
            finally:
                dest_fd.close()

            print(f"Data saved in file {dest!r}")
        except Exception as error:
            print("[STDERR] Error while saving file:", error, file=sys.stderr)
            print("Data not saved.")


if __name__ == "__main__":
    main()
