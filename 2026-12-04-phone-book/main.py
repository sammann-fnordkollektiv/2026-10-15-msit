#!/usr/bin/env python3

import sys

PHONE_BOOK = {}

COLORS = {
    "red": "\033[38;5;196m",
    "orange": "\033[38;5;208m",
    "yellow": "\033[38;5;226m",
    "green": "\033[38;5;46m",
    "cyan": "\033[38;5;51m",
    "blue": "\033[38;5;21m",
    "violet": "\033[38;5;93m",
    "reset": "\033[0m",
}


def print_menu(options: dict) -> None:
    print("\nSelect an action:")
    counter = 1
    for key in options:
        print(f"{counter}. {key}")
        counter += 1
    print()


def get_choice(upper: int, lower: int = 1) -> int:
    choice = input_(f"Enter your choice ({lower}-{upper}): ")
    return validate_as_int_in_range(choice, lower, upper, get_choice)


def validate_as_int_in_range(validate_me: str, lower: int, upper: int, recall) -> int:
    try:
        some_int = int(validate_me)
    except ValueError:
        failed(f"\n{validate_me} is out of range ({lower}-{upper}).")
        return recall(upper)

    if not lower <= some_int <= upper:
        failed(f"\n{validate_me} is out of range ({lower}-{upper}).")
        return recall(upper)

    return some_int


def add_contact() -> None:
    name = input_("Enter the name of the contact: ")
    number = input_(f"Enter the phone number of {name}: ")
    PHONE_BOOK[name] = number


def remove_contact() -> None:
    name = input_("Enter the name of the contact to remove: ")
    if name not in PHONE_BOOK:
        print(f"\nContact {name} not found.")
    else:
        del PHONE_BOOK[name]
        print(f"\nContact {name} has been removed.")


def search_contact() -> None:
    name = input_("Enter the name of the contact to search for: ")
    if name not in PHONE_BOOK:
        print(f"\nContact {name} not found.")
    else:
        print(f"\n{name}'s phone number is {PHONE_BOOK[name]}.")


def view_phone_book() -> None:
    print("\nPhone Book:")
    for name in sorted(PHONE_BOOK):
        print(f"- {name}: {PHONE_BOOK[name]}")


def exit_app() -> None:
    print("\nGoodbye!")
    sys.exit(0)


def failed(message: str) -> None:
    print_color(message, COLORS["red"])


def print_color(message: str, code: str) -> None:
    print(code + message + COLORS["reset"])


def input_(message: str) -> str:
    colored_input = input(message + COLORS["orange"])
    print(COLORS["reset"], end="")
    return colored_input


def main() -> None:
    options = {
        "Add a contact": add_contact,
        "Remove a contact": remove_contact,
        "Search for a contact": search_contact,
        "View the phone book": view_phone_book,
        "Exit": exit_app,
    }

    print("Welcome to the phone book app!")

    while True:
        print_menu(options)
        choice = get_choice(len(options)) - 1
        list(options.values())[choice]()


if __name__ == "__main__":
    main()
