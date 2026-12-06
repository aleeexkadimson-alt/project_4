from book import Book
from library import Library

library = Library()

while True:
    print("\n====БИБЛИОТЕКА====")
    print("1.Добавить книгу")
    print("2.Показать книгу")
    print("3.Взять книгу")
    print("4.Вернуть книгу")
    print("5.Выход")

    choice = input(":")
    if choice == "1":
        ID = len(library.books) + 1
        name = input("Название книги:")
        author = input("Автор:")
        year = int(input("Год издания:"))

        book = Book(ID,name,author,year)
        library.add_book(book)

        print("Книга успешно добавлена!")

    elif choice == "2":
        library.show_books()

    elif choice == "3":
        name = input("Введите название книги:")
        if library.borrow_book(name):
            print("Книга выдана!")
        else:
            print("Книга не найдена или уже выдана!")

    elif choice == "4":
        name = input("Введите название книги:")
        if library.return_book(name):
            print("Книга возвращена!")
        else:
            print("Книга не найдена или не была выдана!")
    elif choice == "5":
        print("До свидания!")
        break
    else:
        print("Неверный выбор!")






