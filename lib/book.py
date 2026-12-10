class Book:
    def __init__(self, title, page_count):
        self.title = title
        # Start with no value, then set it through the setter below
        # so the integer check runs.
        self._page_count = None
        self.page_count = page_count
    pass

    @property
    def page_count(self):
       return self._page_count

    @page_count.setter
    def page_count(self, value):
         # Only accept whole numbers; otherwise tell the user why.
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        print("Flipping the page...wow, you read fast!")

book = Book("Atomic Habits", 320)
print(book.title, book.page_count)
book.turn_page()