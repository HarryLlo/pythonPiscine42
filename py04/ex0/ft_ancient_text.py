#!/usr/bin/env python3
import sys

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        try:
            print(f"Accessing file {sys.argv[1]!r}")
            fd = open(sys.argv[1])
            try:
                content = fd.read()
            finally:
                fd.close()
            print(f"---\n\n{content}---")
            print(f"File {sys.argv[1]!r} closed.\n")
        except Exception as error:
            print(f"Error opening file {sys.argv[1]}: {error}")
