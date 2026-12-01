#!/usr/bin/env python3
import sys
import typing

if __name__ == "__main__":
    print("=== Cyber Archives Recovery ===")
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        try :
            print(f"Accessing file {sys.argv[1]!r}")
            fd = open(sys.argv[1])
            content = fd.read()
            print(f"---\n\n{content}---")
            print(f"File {sys.argv[1]!r} closed.")
        except Exception as error:
            print(f"Errpr opening file {sys.argv[1]}: {error}")

