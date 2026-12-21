from csv import reader
from random import randint
import xml.dom.minidom as minidom


class Book:
    def __init__(self, row):
        self.book_id = row[0]
        self.title = row[1]
        self.book_type = row[2]
        self.author = row[4]
        self.date = row[6]
        self.price = row[7]

    def year(self):
        return self.date.split()[0][-4:]

    def is_long_title(self, length=30):
        return len(self.title) > length

    def __str__(self):
        return (f"Автор: {self.author}; ID: {self.book_id}; "
                f"Название: {self.title}; Тип: {self.book_type}; "
                f"Дата: {self.date}; Цена: {self.price} рублей")


class EnglishBook:
    def __init__(self, row):
        self.book_id = row[0]
        self.title = row[1]
        self.author = row[2]
        self.genre = row[3]
        self.publisher = row[4]
        self.downloads = int(row[5])

    def __str__(self):
        return f"{self.author}. {self.title} - {self.genre}"


class Library:
    def __init__(self, filename, book_class, encoding='windows-1251'):
        self.filename = filename
        self.book_class = book_class
        self.books = self._load(encoding)

    def _load(self, encoding):
        try:
            with open(self.filename, mode='r', encoding=encoding) as f:
                rows = list(reader(f, delimiter=';'))
                return [self.book_class(row) for row in rows[1:]]
        except FileNotFoundError:
            print(f"файл не найден: {self.filename}")
            return []

    def count_long_titles(self, length=30):
        return sum(1 for b in self.books if len(b.title) > length)

    def search_by_author_year(self, author, years):
        author = author.lower()
        return [b for b in self.books
                if author in b.author.lower() and b.year() in years]

    def random_sample(self, n):
        if not self.books:
            return []
        return [self.books[randint(0, len(self.books) - 1)] for _ in range(n)]

    def publishers(self):
        return {b.publisher for b in self.books}

    def most_popular(self, n=20):
        return sorted(self.books, key=lambda b: -b.downloads)[:n]

    def __len__(self):
        return len(self.books)


# ---------- Парсер currency.xml ----------
class CurrencyParser:
    def __init__(self, filename):
        self.filename = filename
        self.currencies = self._parse()

    def _parse(self):
        result = {}
        with minidom.parse(self.filename) as dom:
            dom.normalize()
            for node in dom.getElementsByTagName('Valute'):
                code, nominal = self._read_valute(node)
                if code and nominal:
                    result[code] = nominal
        return result

    @staticmethod
    def _read_valute(node):
        code, nominal = '', 0
        for child in node.childNodes:
            if child.nodeType != 1 or not child.firstChild:
                continue
            if child.tagName == 'CharCode':
                code = child.firstChild.data
            elif child.tagName == 'Nominal':
                nominal = int(child.firstChild.data)
        return code, nominal

    def __str__(self):
        return str(self.currencies)


class ReportWriter:
    def __init__(self, filename):
        self.filename = filename

    def write_books_sample(self, books):
        with open(self.filename, 'w') as f:
            for i, b in enumerate(books, 1):
                f.write(f"{i}) {b.author}. {b.title} - {b.year()} + \n")

    def append_extra(self, publishers, popular_books):
        with open(self.filename, 'a') as f:
            f.write('Все имеющиеся издательства:\n')
            for p in sorted(publishers):
                f.write(f"{p}\n")
            f.write('\n\n20 Самых популярных книг:\n')
            for b in popular_books:
                f.write(f"{b}\n")


def main():
    # Задание 1
    library = Library('books.csv', Book)
    print(f"Книг с названием > 30 символов: {library.count_long_titles(30)}")

    while True:
        author = input('Искать книги 2015 или 2018 автора: ').lower()
        results = library.search_by_author_year(author, {'2015', '2018'})
        if results:
            for b in results:
                print(b)
            print(f"Всего найдено: {len(results)}")
        else:
            print('Совпадений не найдено')
        if input('Продолжить поиск? (y/n): ').lower() == 'n':
            break

    report = ReportWriter('booksInfo.txt')
    report.write_books_sample(library.random_sample(20))

    # Задание 2
    currencies = CurrencyParser('currency.xml')
    print(currencies)

    # Доп. задание
    english_library = Library('books-en.csv', EnglishBook)
    report.append_extra(
        english_library.publishers(),
        english_library.most_popular(20),
    )
    print('Список издательств и 20 популярных книг выведены в booksInfo.txt')


if __name__ == '__main__':
    main()