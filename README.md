## Running the tests

    pipenv install
    pipenv shell
    pytest
    
# Python OOP Lab: Book and Coffee

A small Python project that models a book and a coffee using classes.

## Features

- **Book**: takes a `title` and `page_count` (must be an integer). `turn_page()` prints a message.
- **Coffee**: takes a `size` (Small, Medium, or Large) and a `price`. `tip()` prints a message and adds 1 to the price.

## Usage

    from lib.book import Book
    from lib.coffee import Coffee

    book = Book("Atomic Habits", 320)
    book.turn_page()

    coffee = Coffee("Medium", 5)
    coffee.tip()

## Screenshot

![Program output](images/output.png)