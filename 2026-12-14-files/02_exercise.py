#!/usr/bin/env python3

FILE_IN = "pulp_fiction.txt"
FILE_OUT = "the_wolf.txt"


def exercise():
    quotes = []
    with open(FILE_IN, "r") as royale:
        quote = ""
        start_quoting = False
        last_line_was_newline_only = False
        for line in royale:
            if is_wolf_quote_ending(line, last_line_was_newline_only, start_quoting):
                start_quoting = False
                quotes.append(quote)
                quote = ""
            elif is_wolf_quote_starting(line):
                start_quoting = True
                quote = quote + " " + line
            elif start_quoting:
                quote = quote + " " + line
            if line == "\n":
                last_line_was_newline_only = True

    write_to_file(quotes, FILE_OUT)


def is_wolf_quote_starting(line: str) -> bool:
    return line.endswith("THE WOLF\n")


def is_wolf_quote_ending(
    line: str, last_line_was_newline_only: bool, start_quoting: bool
) -> bool:
    return line == "\n" and last_line_was_newline_only and start_quoting


def write_to_file(lines: list, filename: str):
    create_empty_file(filename)
    with open(filename, "a", encoding="utf-8") as file:
        file.write("".join(lines))


def create_empty_file(filename: str) -> None:
    with open(filename, "w", encoding="utf-8") as file:
        file.write("")


if __name__ == "__main__":
    exercise()
