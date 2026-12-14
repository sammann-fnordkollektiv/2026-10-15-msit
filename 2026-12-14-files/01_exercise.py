#!/usr/bin/env python3

FILE = "pulp_fiction.txt"

# Open a file
royale = open(FILE, "r")
print(royale)
# print(love_letter.read())  # Read a file
# love_letter.clos()  # Close a file

# Optimiert
# kümmert sich um close()
# r = relative
# with open(r"love_letter.txt", "r") as love_letter:
#    print(love_letter.read())

# Writing

# with open("responce.txt", "w") as response:
#    response.write("Who is this?")

# Appending
# with open("response.txt", "a") as response:
#    response.write("\nPS - Thanks for the letter")

# Fehlerbehandlung?
