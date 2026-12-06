from book import Book
from data import read_books,save_file

class Library:
    def __init__(self):
        self.books =[]

        data = read_books()
        for book in data:
            new_book = Book(book["ID"],book["name"],book["author"],book["year"])
            new_book.status = book["status"]
            self.books.append(new_book)

    def save_books(self):
        data = []
        for book in self.books:
            data.append(book.to_dict())
        save_file("books.json", data)

        # with open("books.json", "w") as file:
        #     dump(data,file,indent=4)    

    def add_book(self,book):
        self.books.append(book)
        self.save_books()

    def show_books(self):
        for book in self.books:
            book.show()

    def borrow_book(self,name):
        for book in self.books:
            if book.name == name:
                if book.status == "доступна":
                    book.status = "выдана"
                    self.save_books()
                    return True
                else:
                    return False
        return False

    def return_book(self,name):
        for book in self.books:
            if book.name == name:
                if book.status == "выдана":
                    book.status == "доступна"
                    self.save_books()
                    return True
                else:
                    return False
        return False