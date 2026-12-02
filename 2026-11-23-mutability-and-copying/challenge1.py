# example
original_list = [1, 2, 3, 4, 5]


def challenge(original: list):
    # 1
    print(original)
    # 2
    original[0] = "changed"
    print(original)
    # 3
    original.append("added")
    print(original)
    # 4
    original[2:4] = ["slice1", "slice2", "slice3"]
    print(original)


def main():
    challenge(original_list)


if __name__ == "__main__":
    main()
