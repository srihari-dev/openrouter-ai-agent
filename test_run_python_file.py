from functions.run_python_file import run_python_file


def print_result(label: str, result: str) -> None:
    print(label)
    print("  " + result.replace("\n", "\n  "))


def main() -> None:
    print_result(
        'Result for run_python_file("calculator", "main.py"):',
        run_python_file("calculator", "main.py"),
    )
    print_result(
        'Result for run_python_file("calculator", "main.py", ["3 + 5"]):',
        run_python_file("calculator", "main.py", ["3 + 5"]),
    )
    print_result(
        'Result for run_python_file("calculator", "tests.py"):',
        run_python_file("calculator", "tests.py"),
    )
    print_result(
        'Result for run_python_file("calculator", "../main.py"):',
        run_python_file("calculator", "../main.py"),
    )
    print_result(
        'Result for run_python_file("calculator", "nonexistent.py"):',
        run_python_file("calculator", "nonexistent.py"),
    )
    print_result(
        'Result for run_python_file("calculator", "lorem.txt"):',
        run_python_file("calculator", "lorem.txt"),
    )


if __name__ == "__main__":
    main()