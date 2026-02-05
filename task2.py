class Book:
    def __init__(self, title, author, year, genre):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre

    def __str__(self):
        return f"'{self.title}' - {self.author} ({self.year}) [{self.genre}]"


class BookIterator:
    def __init__(self, books, filter_by=None, filter_value=None):
        self.books = books
        self.filter_by = filter_by
        self.filter_value = filter_value
        self._index = 0

        # Попередня фільтрація для спрощення __next__
        if self.filter_by:
            self.filtered_list = [
                b for b in self.books
                if getattr(b, self.filter_by) == self.filter_value
            ]
        else:
            self.filtered_list = self.books

    def __iter__(self):
        return self

    def __next__(self):
        if self._index < len(self.filtered_list):
            book = self.filtered_list[self._index]
            self._index += 1
            return book
        raise StopIteration


class BookCollection:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def __len__(self):
        return len(self.books)

    def __iter__(self):
        return BookIterator(self.books)

    def by_author(self, author):
        return BookIterator(self.books, filter_by="author", filter_value=author)

    def by_year(self, year):
        return BookIterator(self.books, filter_by="year", filter_value=year)

    def by_genre(self, genre):
        return BookIterator(self.books, filter_by="genre", filter_value=genre)


# Тестування
collection = BookCollection()
collection.add_book(Book("1984", "Orwell", 1949, "Dystopia"))
collection.add_book(Book("Brave New World", "Huxley", 1932, "Dystopia"))
collection.add_book(Book("Dune", "Herbert", 1965, "Sci-Fi"))

print("Всі книги:")
for book in collection:
    print(f"  {book}")

print("\nКниги жанру Dystopia:")
for book in collection.by_genre("Dystopia"):
    print(f"  {book}")