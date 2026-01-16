from functions.get_file_content import get_file_content

def test_one(working_directory, file_path):
    content = get_file_content(working_directory, file_path)
    print(content)
    if content.startswith("Error:"):
        print(content)
    elif len(content) > 10000:
        print(len(content), content.split("...")[1])
    else:
        print(len(content))

def main():
    test_one("calculator", "lorem.txt")
    test_one("calculator", "main.py")
    test_one("calculator", "pkg/calculator.py")
    test_one("calculator", "/bin/cat")
    test_one("calculator", "pkg/does_not_exist.py")

if __name__ == "__main__":
    main()