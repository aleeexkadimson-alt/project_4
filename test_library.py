import pytest
from book import Book
from library import Library

def test_add_book():
    library = Library()
    book = Book(100,"The Hobbit","J.R.R.Tolkien",1937)
    library.add_book(book)
    assert book in library.books

def test_show_books():
    library = Library()
    book1 = Book(101,"The Hobbit","J.R.R.Tolkien",1937)
    book2 = Book(102,"Harry Potter","J.K.Rowling", 1997)

    library.add_book(book1)
    library.add_book(book2)

    assert book1 in library.books
    assert book2 in library.books


def test_borrow_book():
    library = Library()
    library.save_books = lambda: None
    book =Book(103,"Borrow Test 103","Test Author",2020)
    library.books.append(book)
    result = library.borrow_book("Borrow Test 103")

    assert result == True
    assert book.status == "выдана"


def test_return_book():
    library = Library()
    book = Book(104,"Test Book","Test Author",2020)
    book.status = "доступна"
    library.books.append(book)
    result = library.return_book("Test Book")
    assert result == True
    assert book.status == "доступна"



def test_borrow_again():
    library = Library()
    library.save_books = lambda: None
    book = Book(105,"Already Borrowed","Test Author", 2020)
    book.status = "выдана"
    library.books.append(book)
    result = library.borrow_book("Already Borrowed")
    assert result == False
    assert book.status == "выдана"




















