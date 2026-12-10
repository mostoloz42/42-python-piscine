#!/usr/bin/env python3


def secure_archive(f_name: str, op_code: str = 'r',
                   content: str = "") -> tuple[bool, str]:
    try:
        if (op_code != "r" and op_code != "w"):
            raise Exception("Unrecognized operation code")
        success: bool = True
        result: str = ""
        if (op_code == 'w' and content == ""):
            raise Exception("Content to write has not been provided")
        with open(f_name, op_code) as f_manager:
            if op_code == "r":
                result = f_manager.read()
            else:
                f_manager.write(content)
                result = "Content succesfully written to file"
    except Exception as e:
        result = (str(e))
        success = False
    finally:
        return ((success, result))


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("non_existent", "r"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("not_accesible", "r"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    test1_content: tuple[bool, str] = secure_archive("test1", "r")
    print(test1_content)

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("test2", "w", test1_content[1]))
