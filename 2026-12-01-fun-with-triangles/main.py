#!/usr/bin/env python


def print_multiplication_table(n):

    limit = len(str(n * n)) + 1

    # header
    for i in range(0, n + 1):
        end = " " * (limit - (len(str(i))))
        print_(i, end)
    print()

    # body
    for i in range(1, n + 1):
        end = " " * (limit - (len(str(i))))
        print_(i, end)  # first row
        for j in range(1, n + 1):
            end = " " * (limit - (len(str(i * j))))
            print(f"{i * j}", end=end)
        print()
    print()


def print_(n, end=" "):
    if n != 0:
        print(f"{n}", end=end)
    else:
        print(" ", end=end)


# print_multiplication_table(3); print_multiplication_table(5); print_multiplication_table(7);


def print_triangle(n):
    for i in range(1, n + 1):
        print(*range(1, i + 1))
    for i in range(n - 1, 0, -1):
        print(*range(1, i + 1))


# Test your code
# print_triangle(3); print_triangle(5)

if __name__ == "__main__":
    be_running = True
    while be_running:
        n = int(input("Please enter a number: "))
        if n == -1:
            print("Bye!")
            be_running = False
            break
        command = input("Please enter a command (triangle/mp): ")
        if command == "triangle":
            print_triangle(n)
        elif command == "mp":
            print_multiplication_table(n)
