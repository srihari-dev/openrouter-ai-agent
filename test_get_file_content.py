from functions.get_file_content import get_file_content


def print_result(label: str, result: str) -> None:
    print(label)
    print("  " + result.replace("\n", "\n  "))


def main() -> None:
    lorem_result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(lorem_result)}")
    print(f"lorem.txt truncated: {'truncated' in lorem_result}")

    print_result("Result for 'main.py':", get_file_content("calculator", "main.py"))
    print_result("Result for 'pkg/calculator.py':", get_file_content("calculator", "pkg/calculator.py"))
    print_result("Result for '/bin/cat':", get_file_content("calculator", "/bin/cat"))
    print_result("Result for 'pkg/does_not_exist.py':", get_file_content("calculator", "pkg/does_not_exist.py"))


if __name__ == "__main__":
    main()
