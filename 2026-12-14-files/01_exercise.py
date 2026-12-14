#!/usr/bin/env python3

FILE_IN = "pulp_fiction.txt"
FILE_OUT = "vince_and_jules.txt"


def exercise1():
    # Open a FILE_IN
    replaceds = []
    with open(FILE_IN, "r") as royale:
        for line in royale:
            replaced = replace_in_line(line)
            replaceds.append(replaced)
    write_to_file(replaceds, FILE_OUT)


def replace_in_line(line: str) -> str:
    temp1 = line.replace("VINCENT", "XXXREPLACINGXXX")
    temp2 = temp1.replace("JULES", "VINCENT")
    replaced = temp2.replace("XXXREPLACINGXXX", "JULES")
    return replaced


def write_to_file(lines: list, filename: str):
    create_empty_file(filename)
    with open(filename, "a", encoding="utf-8") as file:
        file.write("".join(lines))


def create_empty_file(filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("")


if __name__ == "__main__":
    exercise1()
