# example
my_strings = ["Merry", "Frodo", "Sam", "Pippin"]


def challenge(original: str):
    original[1] = original[1][:0] + "XMAS" + original[1][4:]
    print(original)


def main():
    challenge(my_strings)


if __name__ == "__main__":
    main()
