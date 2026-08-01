from functions.write_file import write_file


def print_result(label: str, result: str) -> None:
    print(label)
    print("  " + result.replace("\n", "\n  "))


def main() -> None:
    print_result(
        "Result for writing lorem.txt:",
        write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
    )
    print_result(
        "Result for writing pkg/morelorem.txt:",
        write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
    )
    print_result(
        "Result for writing /tmp/temp.txt:",
        write_file("calculator", "/tmp/temp.txt", "this should not be allowed"),
    )


if __name__ == "__main__":
    main()