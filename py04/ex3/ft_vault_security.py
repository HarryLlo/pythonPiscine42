#!/usr/bin/env python3

def secure_archive(file: str, rw: int = 0,
                   content: str = "") -> tuple[bool, str]:
    try:
        if rw == 0:
            with open(file) as fd:
                content = fd.read()
        elif rw == 1:
            with open(file, "w") as fd:
                fd.write(content)
                content = "Content successfully written to file"
        else:
            return False, "Invalid type/action"
    except Exception as error:
        content = str(error)
        return False, content

    return True, content
