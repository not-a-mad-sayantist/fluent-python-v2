# Fluent Python, Chapter 1: The Python Data Model and Dunder Methods

Python objects feel consistent because they follow common **protocols**. A list can be iterated, a string can be indexed, a dictionary has a length, and numbers can be added. Custom classes can participate in the same language features by implementing special methods.

Special methods are often called **dunder methods** because their names have double underscores: `__len__`, `__iter__`, and `__add__`.

## 1. The core idea

Normal Python syntax often calls a special method behind the scenes:

| Python syntax       | Protocol method Python uses                       |
| ------------------- | ------------------------------------------------- |
| `len(value)`        | `value.__len__()`                                 |
| `for item in value` | `value.__iter__()` and an iterator's `__next__()` |
| `left + right`      | `left.__add__(right)`                             |
| `left == right`     | `left.__eq__(right)`                              |
| `value[index]`      | `value.__getitem__(index)`                        |
| `with value:`       | `value.__enter__()` and `value.__exit__()`        |
| `repr(value)`       | `value.__repr__()`                                |

Use normal syntax in application code. Implement special methods when creating a class that should behave like a built-in Python object.

```python
numbers = [10, 20, 30]

print(len(numbers))           # Normal, readable code
print(numbers.__len__())      # Equivalent here, but rarely write this directly
```

## 2. Why protocols matter

The Python data model lets generic code work with many object types.

```python
def show_items(items):
    for item in items:
        print(item)


show_items(["Ada", "Grace"])
show_items(("Python", "Rust"))
show_items("Hi")
```

`show_items` does not need to know whether `items` is a list, tuple, or string. It only needs an iterable. When a custom object implements the iterable protocol, it works with the same function.

This is called **duck typing**: code cares about supported behavior, not necessarily an object's exact class. If it behaves like an iterable, Python can iterate over it.

## 3. `__init__`: initializing an object

`__init__` runs after a new instance is created. It initializes attributes; it is not technically the constructor itself because object creation happens earlier in `__new__`.

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


book = Product("Python Book", 25.0)
print(book.name)  # Python Book
```

Add type hints when they improve the contract:

```python
class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price
```

Use `__init__` for object setup. Avoid network calls, file access, or expensive work there unless creating the object genuinely requires it; such work makes construction slow and hard to test.

### `__new__`: creating an object

`__new__` runs before `__init__` and is responsible for creating the instance. Most classes do not need it. Python's default implementation creates the object, then Python calls `__init__` to initialize it.

```python
class Product:
    def __new__(cls, *args, **kwargs):
        print("1. Creating an empty instance")
        return super().__new__(cls)

    def __init__(self, name: str) -> None:
        print("2. Initializing the instance")
        self.name = name


Product("Book")
```

Use `__new__` mainly when subclassing immutable built-in types such as `str`, `int`, or `tuple`, or when controlling instance creation. Do not use it for ordinary setup; `__init__` is the correct default.

## 4. Object representations: `__repr__` and `__str__`

`__repr__` provides an unambiguous developer-facing representation. It is used in the REPL, containers, logs, and debugging output.

`__str__` provides a readable user-facing representation. It is used by `str()` and `print()`.

```python
class Product:
    def __init__(self, name: str, price: float) -> None:
        self.name = name
        self.price = price

    def __repr__(self) -> str:
        return f"Product(name={self.name!r}, price={self.price!r})"

    def __str__(self) -> str:
        return f"{self.name}: ${self.price:.2f}"


book = Product("Python Book", 25.0)
print(repr(book))  # Product(name='Python Book', price=25.0)
print(book)        # Python Book: $25.00
```

If `__str__` is not defined, Python falls back to `__repr__`. Implement `__repr__` first. A good `__repr__` usually includes the class name and enough state to identify the object.

Never include passwords, tokens, private information, or huge data in `__repr__`; logs and tracebacks may expose it.

## 5. Equality: `__eq__`

By default, separate class instances compare by identity. Implement `__eq__` when objects represent values and should compare by their attributes.

```python
class Point:
    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y


print(Point(2, 3) == Point(2, 3))  # True
```

Return `NotImplemented`, not `False`, for an unrelated type. Python can then try the other object's comparison method or produce the normal result.

When equal objects should be dictionary keys or set members, they must also have compatible hashes. Immutable value objects are often best written as frozen dataclasses:

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: float
    y: float
```

## 6. Length and truthiness: `__len__` and `__bool__`

`len(value)` calls `__len__`. The returned value must be a non-negative integer.

```python
class Playlist:
    def __init__(self, songs: list[str]) -> None:
        self.songs = songs

    def __len__(self) -> int:
        return len(self.songs)


playlist = Playlist(["Song A", "Song B"])
print(len(playlist))  # 2
```

For truth checks, Python uses `__bool__` when present. Otherwise, it uses `__len__`: an object with length zero is false-like.

```python
class Balance:
    def __init__(self, amount: float) -> None:
        self.amount = amount

    def __bool__(self) -> bool:
        return self.amount != 0


if Balance(10):
    print("Balance is non-zero")
```

Define `__bool__` only when the meaning is clear. Surprise truthiness makes code difficult to read.

## 7. Making custom objects iterable

An iterable provides `__iter__`. The simplest container implementation delegates to an existing iterable.

```python
class Team:
    def __init__(self, members: list[str]) -> None:
        self.members = members

    def __iter__(self):
        return iter(self.members)


team = Team(["Ada", "Grace", "Linus"])
for member in team:
    print(member)

print(list(team))  # ['Ada', 'Grace', 'Linus']
```

Returning `iter(self.members)` creates a new iterator for each loop, so the container can be iterated more than once.

An **iterator** implements both `__iter__` and `__next__`. Most custom collections should be iterables, not their own iterators. See the iterators note for the full distinction.

## 8. Indexing and slicing: `__getitem__`

Implement `__getitem__` when objects should support bracket access.

```python
class Team:
    def __init__(self, members: list[str]) -> None:
        self.members = members

    def __getitem__(self, index: int | slice):
        return self.members[index]


team = Team(["Ada", "Grace", "Linus"])
print(team[0])    # Ada
print(team[1:])   # ['Grace', 'Linus']
```

Delegating to a list supports both integer indexes and slices. Keep behavior consistent with the built-in type users expect.

## 9. Arithmetic operators: `__add__` and friends

Operator methods let value objects use natural syntax.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Vector:
    x: float
    y: float

    def __add__(self, other: object):
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __abs__(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5


print(Vector(1, 2) + Vector(3, 4))  # Vector(x=4, y=6)
print(abs(Vector(3, 4)))             # 5.0
```

Useful related methods include:

- `__sub__` for `-`
- `__mul__` for `*`
- `__truediv__` for `/`
- `__neg__` for unary `-`
- `__contains__` for `in`
- `__lt__`, `__le__`, `__gt__`, and `__ge__` for ordering

Implement an operator only when it has an obvious, unsurprising meaning. `Vector + Vector` is clear; `User + User` often is not.

### How binary operator dispatch works

For `left + right`, Python roughly follows this process:

1. Call `left.__add__(right)`.
2. If it returns `NotImplemented`, Python may call `right.__radd__(left)`.
3. If neither side supports the operation, Python raises `TypeError`.

```python
class Distance:
    def __init__(self, meters: float) -> None:
        self.meters = meters

    def __add__(self, other: object):
        if isinstance(other, Distance):
            return Distance(self.meters + other.meters)
        return NotImplemented

    def __radd__(self, other: object):
        if other == 0:
            return self  # Allows sum([Distance(...), ...]).
        return NotImplemented

    def __repr__(self) -> str:
        return f"Distance({self.meters})"


print(sum([Distance(2), Distance(3)]))  # Distance(5)
```

The reflected method (`__radd__`) is important when your object appears on the right side of an operator. Return `NotImplemented` for unsupported types so Python can attempt the correct fallback instead of silently producing a wrong answer.

### In-place operators: `__iadd__`

`+=` may mutate an object through `__iadd__`, or it may create a replacement with `__add__` and reassign the name.

```python
numbers = [1, 2]
alias = numbers
numbers += [3]

print(numbers)  # [1, 2, 3]
print(alias)    # [1, 2, 3]; list += mutated the shared list.

values = (1, 2)
alias = values
values += (3,)

print(values)  # (1, 2, 3)
print(alias)   # (1, 2); tuple += created a replacement tuple.
```

This distinction matters whenever objects have aliases. Implement `__iadd__` only when in-place mutation is an expected part of the type's design.

## 10. Callable instances: `__call__`

`__call__` lets an instance be called like a function.

```python
class Multiplier:
    def __init__(self, factor: float) -> None:
        self.factor = factor

    def __call__(self, value: float) -> float:
        return value * self.factor


double = Multiplier(2)
print(double(5))  # 10
```

Use this when an object represents configurable behavior, such as a validator, strategy, decorator, or callback. Use an ordinary function when no object state is needed.

## 11. Context managers: `__enter__` and `__exit__`

The `with` statement uses the context-manager protocol.

```python
class AnnounceBlock:
    def __enter__(self):
        print("Starting")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Finished")
        return False  # Do not suppress exceptions.


with AnnounceBlock():
    print("Working")
```

Use these methods for resources and temporary state that need reliable cleanup. The dedicated context-manager notes explain error handling and generator-based managers in detail.

## 12. Attribute access methods

These methods are powerful but easy to misuse:

- `__getattr__`: runs only when normal attribute lookup fails.
- `__getattribute__`: runs for every attribute lookup.
- `__setattr__`: runs on attribute assignment.

```python
class Settings:
    def __init__(self, values: dict[str, object]) -> None:
        self.values = values

    def __getattr__(self, name: str) -> object:
        try:
            return self.values[name]
        except KeyError as error:
            raise AttributeError(name) from error


settings = Settings({"theme": "dark"})
print(settings.theme)  # dark
```

Avoid overriding `__getattribute__` unless absolutely necessary. Calling `self.attribute` inside it can recursively call itself forever; use `object.__getattribute__(self, name)` when implementing advanced attribute behavior.

## 13. Containment, reversal, and formatting

### `__contains__`

The expression `item in collection` calls `collection.__contains__(item)` when it exists.

```python
class Team:
    def __init__(self, members: list[str]) -> None:
        self.members = members

    def __contains__(self, member: object) -> bool:
        return member in self.members


team = Team(["Ada", "Grace"])
print("Ada" in team)  # True
```

If `__contains__` is absent, Python can fall back to iteration. Implement `__contains__` only when it offers a clearer or faster membership check than looping.

### `__reversed__`

`reversed(value)` uses `__reversed__` when it is defined. Otherwise, Python may use sequence indexing as a fallback.

```python
class RecentMessages:
    def __init__(self, messages: list[str]) -> None:
        self.messages = messages

    def __iter__(self):
        return iter(self.messages)

    def __reversed__(self):
        return reversed(self.messages)


messages = RecentMessages(["first", "second", "third"])
print(list(reversed(messages)))  # ['third', 'second', 'first']
```

### `__format__`

Formatted strings call `__format__`. Use it only when your type has meaningful display formats.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Percentage:
    value: float

    def __format__(self, specification: str) -> str:
        if specification == "percent":
            return f"{self.value:.1%}"
        return format(self.value, specification)


discount = Percentage(0.15)
print(f"{discount:percent}")  # 15.0%
print(f"{discount:.2f}")      # 0.15
```

Do not invent a large formatting language for one class. A named method is often easier to discover and maintain.

## 14. Structural pattern matching and `__match_args__`

Class patterns in `match` statements can use attributes by keyword or position.

```python
from dataclasses import dataclass


@dataclass
class Point:
    x: int
    y: int


def describe(point: Point) -> str:
    match point:
        case Point(0, 0):
            return "origin"
        case Point(x=0):
            return "on the y-axis"
        case Point(y=0):
            return "on the x-axis"
        case Point(x, y):
            return f"point at {x}, {y}"
```

Dataclasses automatically provide `__match_args__` from their non-keyword-only fields, enabling `Point(x, y)` positional matching. For ordinary classes, define it explicitly only when positional matching is natural:

```python
class Color:
    __match_args__ = ("red", "green", "blue")

    def __init__(self, red: int, green: int, blue: int) -> None:
        self.red = red
        self.green = green
        self.blue = blue
```

Prefer keyword patterns such as `Point(x=0)` in public code. They remain clear if field order changes.

## 15. A practical protocol map

| Desired behavior | Implement | Normal user syntax |
| --- | --- | --- |
| Useful debugging display | `__repr__` | `repr(value)`, REPL output |
| User-readable display | `__str__` | `print(value)` |
| Compare by value | `__eq__` | `left == right` |
| Use as a set item/key | compatible `__eq__` and `__hash__` | `{value}`, `{value: data}` |
| Count items | `__len__` | `len(value)` |
| Loop over values | `__iter__` | `for item in value` |
| Return next item | `__next__` | `next(iterator)` |
| Index or slice | `__getitem__` | `value[index]` |
| Add or combine values | `__add__` | `left + right` |
| Support reverse-side addition | `__radd__` | `other + value` |
| Mutate through an operator | `__iadd__` | `value += other` |
| Membership test | `__contains__` | `item in value` |
| Reverse iteration | `__reversed__` | `reversed(value)` |
| Custom display format | `__format__` | `f"{value:spec}"` |
| Call an instance | `__call__` | `value(arguments)` |
| Manage a resource | `__enter__`, `__exit__` | `with value:` |
| Positional class pattern | `__match_args__` | `case Class(value):` |

## 16. Naming rules and warnings

Not every underscore name is a dunder method:

| Form | Meaning |
| --- | --- |
| `_name` | Convention: internal or non-public attribute |
| `__name` | Name mangling inside a class; avoids accidental subclass conflicts |
| `name_` | Normal name with trailing underscore to avoid a keyword conflict, such as `class_` |
| `__name__` | Special method or special module attribute defined by Python's data model |

Do not invent dunder names or depend on undocumented ones. Implement documented protocol methods from the Python language reference. Third-party libraries may define their own special-looking hooks, but those are library APIs, not general Python protocols.

Avoid calling special methods directly in ordinary code. Prefer `len(value)`, `repr(value)`, `iter(value)`, and operators. Built-ins and operators can handle protocol fallbacks correctly and make intent clearer.

## 17. Advanced detail: special-method lookup

Python often looks up special methods on the **class**, not on an individual instance. This makes language syntax consistent and efficient.

```py
class Bag:
    def __len__(self) -> int:
        return 2


bag = Bag()
bag.__len__ = lambda: 100

print(bag.__len__())  # 100: direct attribute call uses the instance attribute.
print(len(bag))        # 2: len() uses Bag.__len__.
```

This is advanced behavior, but it explains why assigning a dunder method to one instance does not reliably change the behavior of built-in syntax. Define protocol methods on the class.

## 18. Benefits and tradeoffs

### Benefits

- Custom objects become natural to use with Python syntax and built-ins.
- Generic functions can work with many types through shared protocols.
- Good `__repr__` and value equality make debugging and tests clearer.
- Small value objects can model a domain more safely than loose dictionaries.

### Tradeoffs

- Too many operators or implicit behaviors can make a class surprising.
- Incorrect equality and hashing can break dictionaries and sets.
- Attribute-access hooks can hide errors and create recursion bugs.
- Implementing a protocol partly can confuse users; document the supported behavior.

## 19. Practical rules

- Start with explicit methods and data attributes; add a dunder method only when normal Python syntax becomes genuinely clearer.
- Implement `__repr__` for domain objects that appear in logs, tests, or the REPL.
- Return `NotImplemented` for unsupported operand or comparison types.
- Keep operators unsurprising and preserve immutability for value objects when possible.
- Consider aliases before implementing an in-place operation such as `__iadd__`.
- Prefer keyword patterns over positional class patterns when matching public data structures.
- Prefer `@dataclass` for ordinary data containers rather than writing `__init__`, `__repr__`, and `__eq__` manually.
- Do not create undocumented dunder methods or use them as ordinary method names.
- Read the official data-model documentation before implementing an advanced protocol.

## 20. Practice

1. Create a `Book` class with `__repr__` and `__str__`; compare their output.
2. Create a frozen `Money` dataclass with a currency and amount, then implement `__add__` that rejects different currencies.
3. Create a `Playlist` class with `__len__`, `__iter__`, and `__getitem__`.
4. Create a callable `RangeValidator` object that returns whether a number is within a configured range.
5. Create a context manager that temporarily changes a setting and restores it in `__exit__`.
6. Verify that two equal immutable value objects behave correctly in a set.
7. Explain why `len(instance)` can differ from `instance.__len__()` after assigning `__len__` to one instance.
8. Implement `Distance.__radd__` so `sum()` can combine a list of distances.
9. Create a `Percentage` value object that supports both regular numeric formatting and a `:percent` format specification.
10. Use a dataclass in a `match` statement and explain the difference between positional and keyword patterns.
