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
        handle_failed_get_choice(validate_me, recall, lower, upper)
    if not lower <= some_int <= upper:
        handle_failed_get_choice(validate_me, recall, lower, upper)

    return some_int


def handle_failed_get_choice(validate_me, recall, lower, upper):
    failed(
        f"\n{validate_me} is not a valid choice. Please select a number "
        + f"between {lower} and {upper}."
    )
    return recall(upper)


def add_contact() -> None:
    name = input_("Enter the name of the contact: ")
    validate_me = input(f"Enter the phone number of {name}: ")
    number = validate_as_phone_number(validate_me, add_contact)
    PHONE_BOOK[name] = number


def validate_as_phone_number(validate_me: str, recall) -> str:
    """
    Validate a phone number:
    1. Only digits, '-' or '+'
    2. Must have exactly one '-'
    3. A '+' must be the first character only
    4. Amount of digits between [6..11]
    """
    digit_count = sum(char.isdigit() for char in validate_me)  # 4. is more readable
    #    this way.

    is_valid = (
        all(char.isdigit() or char in "-+" for char in validate_me)
        and validate_me.count("-") == 1
        and (
            "+" not in validate_me
            or (validate_me.startswith("+") and validate_me.count("+") == 1)
        )
        and 6 <= digit_count <= 11
    )

    if is_valid:
        return validate_me

    failed(
        f"\n{validate_me} is not a valid phone number. It should contain only "
        + "digits, one optional hyphen (-), or a plus sign (+) at the start. "
        + " It must contain 6 to 11 digits."
    )
    return recall()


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
        list(options.values())[choice]()  # system exit in function more elegant
        # than breaking here if choice == 5


if __name__ == "__main__":
    main()
