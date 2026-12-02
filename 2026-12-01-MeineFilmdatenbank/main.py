#!/usr/bin/env python3

import random
import time
from difflib import get_close_matches
from statistics import mean, median

import matplotlib.pyplot as plt

# Dictionary to store the movies and the rating
MOVIES = {
    "The Shawshank Redemption": 9.5,
    "Pulp Fiction": 8.8,
    "The Room": 3.6,
    "The Godfather": 9.2,
    "The Godfather: Part II": 9.0,
    "The Dark Knight": 9.0,
    "12 Angry Men": 8.9,
    "Everything Everywhere All At Once": 8.9,
    "Forrest Gump": 8.8,
    "Star Wars: Episode V": 8.7,
}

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


def print_splashscreen(show: bool, seconds: int) -> None:
    if show:
        print_rainbow("""
    __  ___          __  ___           _
   /  |/  /_  __    /  |/  /___ _   __(_)__  _____
  / /|_/ / / / /   / /|_/ / __ \ | / / / _ \/ ___/
 / /  / / /_/ /   / /  / / /_/ / |/ / /  __(__  )
/_/  /_/\__, /   /_/  /_/\____/|___/_/\___/____/
    ___/____/   __        __
   / __ \____ _/ /_____ _/ /_  ____ _________
  / / / / __ `/ __/ __ `/ __ \/ __ `/ ___/ _ \\
 / /_/ / /_/ / /_/ /_/ / /_/ / /_/ (__  )  __/
/_____/\__,_/\__/\__,_/_.___/\__,_/____/\___/
        """)
        time.sleep(seconds)


def print_menu(options: dict) -> None:
    print("Menu:\n")
    counter = 1
    for key in options:
        print(f"{counter}. {key}")
        counter += 1
    print()


def get_choice(upper: int, lower=1):
    choice = input_(f"Enter choice ({lower}-{upper}): ")
    choice = validate_as_int_in_range(choice, lower, upper, get_choice)
    print(f"choice {choice}")
    return choice


def validate_as_int_in_range(validate_me: str, lower: int, upper: int, recall) -> int:
    validated = -1
    try:
        some_int = int(validate_me)
    except ValueError:
        failed(f"\n{validate_me} is out of range ({lower}-{upper}).")
        recall(upper)

    if not lower <= some_int <= upper:
        failed(f"\n{validate_me} is out of range ({lower}-{upper}).")
        recall(upper)
    else:
        validated = int(some_int)

    print()
    return validated


def list_movie():
    amount = len(MOVIES)
    print(f"\n{amount} movies in total")
    for movierating in MOVIES.items():
        print(unpack_movie_tupel(movierating, ":"))
    press_enter()


def press_enter() -> None:
    input_("\nPress enter to continue ")
    print()


def add_movie():
    title = input_("Enter new movie name: ")
    rating = get_rating()
    MOVIES[title] = rating
    print(f"Movie {title} successfully added")
    press_enter()


def get_rating():
    rating = input_("Enter new movie rating (0-10): ")
    rating = validate_as_int_in_range(rating, 0, 10, get_rating)
    return rating


def delete_movie():
    title = input_("Enter a movie name to delete: ")
    if title not in MOVIES:
        print_movie_does_not_exist(title)
    else:
        del MOVIES[title]
        print(f"Movie {title} successfully deleted")
    press_enter()


def print_movie_does_not_exist(title: str) -> None:
    failed(f"Movie {title} doesn't exist!")


def update_movie():
    title = input_("Enter movie name: ")
    if title not in MOVIES:
        print_movie_does_not_exist(title)
    else:
        rating = get_rating()
        MOVIES[title] = rating
        print(f"Movie {title} successfully updated")
    press_enter()


def stats():
    ratings = MOVIES.values()
    average_rating = mean(ratings)
    median_rating = median(ratings)
    best_movies, worst_movies = get_best_and_worst_movie()
    print(f"Average rating: {average_rating:.2f}")
    print(f"Median rating: {median_rating:.2f}")
    print(f"Best movie: {best_movies}")
    print(f"Worst movie: {worst_movies}")
    press_enter()


def unpack_movie_tupel(tupel, seperator=","):
    return f"{tupel[0]}{seperator} {tupel[1]}"


def get_best_and_worst_movie() -> [(str, int)]:
    best_rating = max(MOVIES.values())
    best_movies = []
    worst_rating = min(MOVIES.values())
    worst_movies = []
    for title, rating in MOVIES.items():
        if rating == best_rating:
            best_movies.append((title, rating))
        elif rating == worst_rating:
            worst_movies.append((title, rating))
    return string_list_of(best_movies), string_list_of(worst_movies)


def string_list_of(movies: []) -> str:
    beautified = []
    for movie in movies:
        beautified.append(unpack_movie_tupel(movie))
    return ", ".join(beautified)


def random_movie():
    title, rating = random.choice(list(MOVIES.items()))
    print(f"Your movie for tonight: {title}, it's rated {rating}")
    press_enter()


def search_movie():
    part = input_("Enter part of movie name: ")
    for title, rating in MOVIES.items():
        print("hel")
        if part == title.lower():
            print(unpack_movie_tupel((title, rating)))
            break
        elif part in title.lower():
            print(unpack_movie_tupel((title, rating), ":"))
    press_enter()


def do_fuzzy_search():
    part = input_("Enter fuzzy part of movie name: ")

    print(f"The movie {part} does not exist. Did you mean:")
    matches = get_close_matches(part, MOVIES.keys(), n=3, cutoff=0.1)
    counter = 1
    for match in matches:
        print(f"{counter}. {match}")
        counter += 1
    choice = get_choice(len(matches))
    title = matches[choice - 1]
    rating = MOVIES[title]
    print(unpack_movie_tupel((title, rating), ":"))
    press_enter()


def movies_sorted_by_rating():
    sorted_movies = dict(sorted(MOVIES.items(), key=lambda item: item[1], reverse=True))
    for titlerating in sorted_movies.items():
        print(unpack_movie_tupel(titlerating))
    press_enter()


def create_histogram(bins=10, edgecolor="black"):
    values = MOVIES.values()
    plt.hist(values, bins=bins, edgecolor=edgecolor)
    plt.xlabel("Rating")
    plt.ylabel("Rated Movies")
    plt.title("Histogram")
    filename = input_("Enter filename of histogram: ")
    if filename != "main.py":
        plt.savefig(filename)
        print("Histogram successfully saved.")
    press_enter()


def failed(message):
    print_color(COLORS["red"], message)


def print_color(
    message,
    code: str,
) -> None:
    print(code + message + COLORS["reset"])


def print_rainbow(message: str) -> None:
    lines = message.split("\n")
    colors = list(COLORS.values())
    counter = 0
    for line in lines:
        print_color(line, colors[counter])
        counter = (counter + 1) % (len(colors) - 1)  # minus reset


def input_(message: str):
    colored_input = input(message + COLORS["orange"])
    print(COLORS["reset"], end="")
    return colored_input


def main():

    options = {
        "List movies": list_movie,
        "Add movie": add_movie,
        "Delete movie": delete_movie,
        "Update movie": update_movie,
        "Stats": stats,
        "Random movie": random_movie,
        "Search movie": search_movie,
        "Movies sorted by rating": movies_sorted_by_rating,
        "Save Histogram": create_histogram,
        "Fuzzy search movie": do_fuzzy_search,
    }

    # Your code here
    print_splashscreen(show=True, seconds=2)
    while True:
        print_menu(options)
        choice = get_choice(len(options)) - 1  # list starts at 0
        list(options.values())[choice]()


if __name__ == "__main__":
    main()
