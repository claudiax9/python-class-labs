"""
Design a set of Python classes that simulate basic data structures: a Stack and a Queue.
Both structures should inherit from a common abstract base class,
since they share similar operations but behave differently when adding or removing elements.

Requirements:

    - Create a base class called DataStructure, which defines:
        an internal list _items to store the elements
        the following methods:
            push(item) — adds an element to the data structure
            pop() — removes and returns an element, depending on the structure’s behavior
            peek() — returns (without removing) the next element to be removed, or None if empty
            is_empty() — returns True if the structure has no elements

    - Create subclasses Stack and Queue


    Both Stack and Queue should handle the case when the structure is empty — in that case, pop() and peek() must return None instead of raising an error.
"""

from abc import ABC, abstractmethod

# clasa de baza abstracta
class DataStructure(ABC):
    def __init__(self):
        # lista interna pentru stocarea elementelor
        self._items = []

    def is_empty(self):
        # return true daca structura nu are elem
        return len(self._items) == 0

    @abstractmethod
    def push(self, item):
        # adauga un elem - implementata in subclase
        pass

    @abstractmethod
    def pop(self):
        pass

    @abstractmethod
    def peek(self):
        # return next elem fara sa l elimine
        pass


# stiva - lifo
class Stack(DataStructure):
    def push(self, item):
        # adaug la sfarsitul listei - varful stivei
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        # scot ultimul elem adaugat
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self._items[-1]


# coada - fifo
class Queue(DataStructure):
    def push(self, item):
        # adaug la sfarsitul listei
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            return None
        # scot primul elem adaugat - index 0
        return self._items.pop(0)

    def peek(self):
        if self.is_empty():
            return None
        return self._items[0]


print("test stiva")
stiva = Stack()
stiva.push(10)
stiva.push(20)
print(f"Peek: {stiva.peek()}") # 20
print(f"Pop: {stiva.pop()}") # elimin 20
print(f"Pop: {stiva.pop()}") # elimin 10
print(f"Pop gol: {stiva.pop()}") # return none

print("\ntest coada")
coada = Queue()
coada.push("Primul")
coada.push("Al doilea")
print(f"Peek: {coada.peek()}") # Primul
print(f"Pop: {coada.pop()}") # elimin Primul
print(f"Pop: {coada.pop()}") # elimin Al doilea
print(f"Pop gol: {coada.pop()}") # return None