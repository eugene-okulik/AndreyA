class Book:
    page_material = 'бумага'
    presence_of_text = True

    def __init__(self, book_title, author, number_of_pages, isbn, is_reserved):
        self.book_title = book_title
        self.author = author
        self.number_of_pages = number_of_pages
        self.isbn = isbn
        self.is_reserved = is_reserved

    def print_info(self):
        if self.is_reserved:
            print(f"Название: {self.book_title}, Автор: {self.author}, "
                  f"страниц: {self.number_of_pages}, "
                  f"материал: {Book.page_material}, "
                  f"зарезервирована")
        else:
            print(f"Название: {self.book_title}, Автор: {self.author}, "
                  f"страниц: {self.number_of_pages}, "
                  f"материал: {Book.page_material}")


book_1 = Book('Идиот', 'Достоевский', 624,
              '978-5-389-06328-4', True)
book_2 = Book('Бесы', 'Достоевский', 608,
              '978-5-17-090234-5', False)
book_3 = Book('Игрок', 'Достоевский', 288,
              '978-5-389-05678-9', False)
book_4 = Book('Братья Карамазовы', 'Достоевский',
              992, '978-5-389-06329-1', False)
book_5 = Book('Преступление и наказание', 'Достоевский',
              672, '978-5-389-06330-8', False)

books = [book_1, book_2, book_3, book_4, book_5]
for book in books:
    book.print_info()


class SchoolTextbook(Book):

    def __init__(self, book_title, author, number_of_pages, isbn,
                 is_reserved, subject, group, presence_of_assignments):
        super().__init__(book_title, author, number_of_pages, isbn,
                         is_reserved)
        self.subject = subject
        self.group = group
        self.presence_of_assignments = presence_of_assignments

    def print_info(self):
        if self.is_reserved:
            print(f"Название: {self.book_title}, Автор: {self.author}, "
                  f"страниц: {self.number_of_pages}, "
                  f"предмет: {self.subject}, "
                  f"класс: {self.group}, зарезервирована")
        else:
            print(f"Название: {self.book_title}, Автор: {self.author}, "
                  f"страниц: {self.number_of_pages}, "
                  f"предмет: {self.subject}, "
                  f"класс: {self.group}")


book_6 = SchoolTextbook('Математика. 3 класс', 'Моро',
                        325, '978-5-09-086670-4',
                        True, 'Математика', '3',
                        True)
book_7 = SchoolTextbook('История средних веков', 'Мединский',
                        410, '978-5-09-097840-1',
                        False, 'История', '6',
                        False)
book_8 = SchoolTextbook('География России', 'Алексеев',
                        382, '978-5-09-097830-2',
                        False, 'География', '8',
                        True)

textbooks = [book_6, book_7, book_8]
for book in textbooks:
    book.print_info()
