try:
    with open("sample.txt", "r") as file:
        content = file.read()

    words = content.split()
    lines = content.splitlines()
    characters = len(content)

    print("Number of Words:", len(words))
    print("Number of Lines:", len(lines))
    print("Number of Characters:", characters)

except FileNotFoundError:
    print("File not found!")
