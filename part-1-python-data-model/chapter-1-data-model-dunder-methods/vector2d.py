"""
vector2d.py: a simplistic class demonstrating some special methods
It is simplistic for didactic reasons. It lacks proper error handling,
especially in the ``__add__`` and ``__mul__`` methods.
This example is greatly expanded later in the book.
Addition::
    >>> v1 = Vector(2, 4)
    >>> v2 = Vector(2, 1)
    >>> v1 + v2
    Vector(4, 5)
Absolute value::
    >>> v = Vector(3, 4)
    >>> abs(v)
    5.0
Scalar multiplication::
    >>> v * 3
    Vector(9, 12)
    >>> abs(v * 3)
    15.0
"""

import math


class Vector:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __repr__(self):
        """
        The __repr__ special method is called by the repr built-in to get the string representation
        of  the  object  for  inspection.  Without  a  custom  __repr__,  Python’s  console
        would display a Vector instance <Vector object at 0x10e100070>.


        r in {self.x!r} is an f-string conversion flag. It calls repr(self.x) instead of str(self.x).
        >>> Vector("hello", "world")
        "Vector('hello', 'world')"
        Without !r, both values would have no quotes:
        >>> Vector("hello", "world")
        'Vector(hello, world)'

        The !r conversion is useful in __repr__ because a representation should accurately distinguish types and be usable for debugging.
        Other f-string conversion flags:

        !s calls str()
        !r calls repr()
        !a calls ascii()
        """
        print(f"Calling __repr__ for Vector({self.x}, {self.y})")
        return f"Vector({self.x!r}, {self.y!r})"

    def __str__(self):
        """
        The __str__ special method is called by the str built-in to get the string representation of the object for display.
        Without a custom __str__, Python’s console would display the same as __repr__.

        If you only implement one of these special methods in Python __str__ or __repr__, choose __repr__.

        read: https://stackoverflow.com/questions/1436703/what-is-the-difference-between-str-and-repr
        """
        return f"({self.x}, {self.y})"

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __bool__(self):
        """
        By  default,  instances  of  user-defined  classes  are  considered  truthy,  unless  either
        __bool__ or __len__ is implemented. Basically, bool(x) calls x.__bool__() and uses
        the result. If __bool__ is not implemented, Python tries to invoke x.__len__(), and
        if that returns zero, bool returns False. Otherwise bool returns True.
        """
        return bool(abs(self))

    def __add__(self, other):
        x = self.x + other.x
        y = self.y + other.y
        return Vector(x, y)

    def __mul__(self, scalar):
        return Vector(self.x * scalar, self.y * scalar)


print(Vector(3, 4))  # Output: Vector(3, 4)

