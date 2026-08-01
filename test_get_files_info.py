from functions.get_files_info import get_files_info


def print_result(label: str, result: str) -> None:
    print(label)
    print("  " + result.replace("\n", "\n  "))


def main() -> None:
    print_result("Result for current directory:", get_files_info(".", "calculator"))
    print_result("Result for 'pkg' directory:", get_files_info("pkg", "calculator"))
    print_result("Result for '/bin' directory:", get_files_info("/bin", "calculator"))
    print_result("Result for '../' directory:", get_files_info("../", "calculator"))


if __name__ == "__main__":
    main()