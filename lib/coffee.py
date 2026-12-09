#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        self._size = None
        self.size = size
        self.price = price
    pass

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in ("Small", "Medium", "Large"):
            self._size = value 
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        print("This coffee is Great, here's a tip!")
        self.price += 1

coffee = Coffee("Medium", 5)
print(coffee.size, coffee.price)
coffee.tip()
print(coffee.price)

bad_coffee = Coffee("Huge", 5)