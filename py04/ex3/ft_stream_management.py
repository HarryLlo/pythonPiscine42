#!/usr/bin/env python3
import sys

def secure_archive(file: str, rw: int = 0, content: str = "") -> tuple[bool, str]:
    success = False
    with open(file) as fd:
        if rw == 0:
            content = fd.read()
            success = True
        elif rw == 1:
            fd.write(content)
            success = True
    return success, content



def main() -> None:
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("/not/existing/file"))


if __name__ == "__main__":
    main()
