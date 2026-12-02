# example
original_string = "Hello World!"


def challenge(original: str):
    # 1
    print(original)
    # 2
    original = original[:2] + "X" + original[3:]
    print(original)
    # 3
    original = original + "N"
    print(original)
    # 4
    original = original[:1] + "ABCD" + original[5:]
    print(original)


def main():
    challenge(original_string)


if __name__ == "__main__":
    main()
