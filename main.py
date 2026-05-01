class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def read(self):
        print(f"{self.title} o'qilmoqda")


class Ebook(Book):
    def __init__(self, title, author, pages, file_size, format):
        super().__init__(title, author, pages)
        self.file_size = file_size
        self.format = format

    def read(self):
        super().read()
        print(f"Format: {self.format}")
        print(f"File_size: {self.file_size}")


e1 = Ebook("O'tkan kunlar", "A.Qodiriy", 120, 12, 24)
e1.read()
