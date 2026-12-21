#1
class Book:
    def __init__(self, pages_count, time_per_page, picture_count):
        self.pages_count = pages_count
        self.time_per_page = time_per_page
        self.picture_count = picture_count

    def time_to_read(self):
        return self.pages_count * self.time_per_page

    def __gt__(self, other):
        if type(self) == type(other):
            return self.pages_count > other.pages_count
        else: 
            raise TypeError(f"нельзя сравнить {type(self)} и {type(other)}")

class Encyclopedia(Book):
    def __init__(self, pages_count, time_per_page, picture_count, article):
        super().__init__(pages_count, time_per_page, picture_count)
        self.article = article

    def articles_per_page(self):
        return self.article / self.pages_count

class Phone_book(Book):
    def __init__(self, pages_count, time_per_page, picture_count, phone_numbers):
        super().__init__(pages_count, time_per_page, picture_count)
        self.phone_numbers = phone_numbers

    def phone_numbers_per_page(self):
        return self.phone_numbers / self.pages_count

b1 = Book(100, 2, 10)
print(b1.time_to_read())
b2 = Book(200, 3, 20)
print(b2 > b1)
e1 = Encyclopedia(300, 4, 30, 150)
print(e1.articles_per_page())

p1 = Phone_book(500, 6, 50, 250)
print(p1.phone_numbers_per_page())
print(e1 > b1)

