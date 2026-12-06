class Book:
    def __init__(self,ID,name,author,year):
        self.ID = ID
        self.name = name
        self.author = author
        self.year = year
        self.status = "доступна"


    def show(self):
        print(f"\nID:{self.ID}\nName:{self.name}\nAuthor:{self.author}\nYear:{self.year}\nStatus:{self.status}")


    def to_dict(self):
        return{"ID": self.ID,"name": self.name,"author": self.author,"year": self.year, "status": self.status}