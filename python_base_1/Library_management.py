# Collection of books
# add books
# remove books
# check availability
import os

books = [
    "python",
    "cpp",
    "ruby",
    "pearl",
    "os",
    "jarvis",
    "psychology",
    "time",
    "physics",
    "maths",
    "earth",
    "universe",
]


def ab_kya():
    kya = int(input("press 1 to go to main page, and 2 to exit : "))
    if kya == 1:
        main()
    elif kya == 2:
        print("Thanks for visiting library.")
        return 0
    else:
        print("Invalid input!")
        ab_kya()


def add_books():
    os.system("cls")
    bok_entry = input("Enter name of book u want to add : ")
    books.append(bok_entry)
    print(f"{bok_entry} is successfully added to the library.\n\n")
    ab_kya()


def rem_books():
    os.system("cls")
    bok_rem = input("Enter name of book u want take : ")
    books.remove(bok_rem)
    print(f"{bok_rem} is successfully removed from the library.\n\n")
    ab_kya()


def books_list():
    # for x in books:
    os.system("cls")
    for m in range(len(books)):
        print(f"{m + 1}: {books[m]}")
    print("")
    ab_kya()


def main():
    os.system("cls")
    print("\n\nWELCOME TO LIBRARY")
    print("Select one option :")
    print("1: Check book list")
    print("2: Take a book")
    print("3: Return a book")
    opt = int(input("Enter option : "))

    if opt == 1:
        books_list()
    elif opt == 2:
        rem_books()
    elif opt == 3:
        add_books()
    else:
        print("Invalid Input!")
        ab_kya()


main()
