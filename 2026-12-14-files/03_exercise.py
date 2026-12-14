#!/usr/bin/env python3

FILE_IN = "imdb_top_1000.csv"
FILE_OUT = "imdb_1994.csv"


def exercise():
    lines = []
    with open(FILE_IN, "r") as imdb:
        line = ""
        for line in imdb:
            if ",1994," in line:
                lines.append(line)
    write_to_file(lines, FILE_OUT)


def write_to_file(lines: list, filename: str):
    create_empty_file(filename)
    with open(filename, "a", encoding="utf-8") as file:
        file.write("".join(lines))


def create_empty_file(filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("")


if __name__ == "__main__":
    exercise()
