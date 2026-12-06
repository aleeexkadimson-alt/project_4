from json import *


def load_file(path):
    with open(path, "r") as file:
        return load(file)


def dump_file(path,name_book):
    with open(path, "w") as file:
        dump(name_book,file,indent=4)

def save_file(path,books):
    dump_file(path,books)


def read_books():
    return load_file("books.json")


def add_book(book):
    books = read_books()
    books.append(book.to_dict())
    save_file("books.json",books)
    return (f"Добавил книгу {book}")
