"""
CONSOLIDATED PYTHON NOTES
========================
Combined from:
  1. python.py
  2. python_practice.py
  3. python2_30daysofcode.py

Redundant explanations and repeated examples have been consolidated. Distinct topics,
methods, exercises and useful examples have been retained. Broken/incomplete examples
were corrected, and potentially destructive examples are guarded or commented out.

Run this file with:
    python consolidated_python_notes.py

The examples are grouped into functions so importing this file does not execute them.
"""

from __future__ import annotations

import math
import os
import pickle
import random
from functools import reduce
from pathlib import Path
from typing import Any


# =============================================================================
# 1. VARIABLES, DATA TYPES, PRINTING AND TYPE CONVERSION
# =============================================================================

def basics_demo() -> None:
    # Python is dynamically typed; a variable does not need a declared type.
    integer_value = 10
    float_value = 12.70
    string_value = "Hello, Python!"
    boolean_value = True
    none_value = None
    complex_value = 5j

    print(integer_value, float_value, string_value, boolean_value, none_value)
    print(type(integer_value), type(float_value), type(string_value))
    print(type(boolean_value), type(none_value), type(complex_value))

    # A variable can be reassigned to a value of another type.
    value = 5
    value = "John"
    print(value)

    # Multiple assignment.
    first, second, third = "apple", "ball", "cat"
    same_a = same_b = same_c = "orange"
    print(first, second, third, same_a, same_b, same_c)

    # print(): sep controls separators; end controls the ending.
    print("Tushar", 2, 7, sep="~", end="007\n")
    print(23, 45, sep="-", end="007")           #if we don't pass \n with end then the next line of code i.e 200 will be in line with this line.
    print(200)

    print(23, 45, sep="-", end="007\n")
    print(200)
    
    # Explicit type conversion.
    numeric_text = "77"
    print(10 + int(numeric_text))
    print(float(10), int(22.9), complex(7), str(22))

    # Implicit conversion: int + float produces a float.
    print(1 + 5.2)

    # input() returns a string; convert it before arithmetic.
    # name = input("Enter your name: ")
    # birth_year = int(input("Enter your birth year: "))
    # age = 2026 - birth_year
    # print(f"Hello {name}; you are approximately {age}.")


# =============================================================================
# 2. OPERATORS, COMPARISONS AND LOGICAL OPERATORS
# =============================================================================

def operators_demo() -> None:           # -> None is a return type hint which is not mandatory
    a, b = 10, 20
    print(a + b)   # addition
    print(a - b)   # subtraction
    print(a * b)   # multiplication
    print(b / a)   # true division
    print(b // 3)  # floor division
    print(b % 3)   # modulus
    print(2 ** 3)  # exponentiation

    price = 15
    print(price > 10 and price < 20)
    print(price > 10 or price > 20)
    print(not price > 10)

    # Comparisons: <, >, <=, >=, ==, !=
    print(a == b, a != b, a <= b)


# =============================================================================
# 3. STRINGS
# =============================================================================

def strings_demo() -> None:
    text = "Hello, from the World!"
    multiline = """Hello,
my name is Python.
This is a multiline string."""

    print(text[0], text[4])
    print(text[3:5], text[:5], text[3:], text[-5:-2])
    print(len(text))
    print("World" in text)

    for character in text:
        print(character)

    # Strings are immutable: these methods return new strings.
    print(text.upper())
    print(text.lower())
    print("   Hello, world   ".strip())
    print("   Hello, world   ".lstrip())
    print("Hello, world!!!".rstrip("!"))
    print(text.replace("World", "Python"))
    print("apple,banana,kiwi".split(","))
    print("This is a string".split(" "))

    sample = "sbc pQR NmO"
    print(sample.capitalize())
    print(sample.title())
    print(sample.swapcase())
    print(sample.index("p"))
    print("WelcomeWorld".isalnum())
    print("Welcome".isalpha())
    print("welcome".islower())
    print("Tushar\n".isprintable())
    print("    ".isspace())
    print("Hello World".istitle())
    print("Hello".startswith("He"))
    print("Hello".endswith("lo"))
    print("banana".count("a"))
    print("banana".find("na"))   # -1 if not found
    print("banana".index("na"))  # raises ValueError if not found
    print("Hello".center(20))

    # Escape characters.
    quoted = 'The name is "Tushar".'
    print(quoted)
    print("First line\nSecond line\tTabbed")

    # str.format() and f-strings.
    first_name, last_name = "Tushar", "Annam"
    print("First name: {} and Last name: {}".format(first_name, last_name))
    print("First name: {1} and Last name: {0}".format(last_name, first_name))
    print(f"First name: {first_name}, Last name: {last_name}")
    print(f"Literal braces: {{first_name}}")
    amount = 69.239999
    print(f"Amount rounded to 3 decimals: {amount:.3f}")

    # String slicing with negative indexes.
    name = "Harry"
    print(name[-4:-2], name[:3], name[-2:])


# =============================================================================
# 4. CONDITIONALS AND MATCH-CASE
# =============================================================================

def conditionals_demo() -> None:
    temperature = 25
    if temperature > 30:
        print("It's too hot; drink plenty of water.")
    elif temperature > 20:
        print("It's a nice day.")
    elif temperature > 10:
        print("It's a bit cold.")
    else:
        print("It's too cold.")

    a, b = 10, 20
    if a > b:
        print("a is greater than b")
    elif a < b:
        print("a is smaller than b")
    else:
        print("a is equal to b")

    if a > 5 and b < 50:
        print("Both conditions are true")
    if a > 5 or b > 50:
        print("At least one condition is true")

    # Conditional expression (ternary expression).
    result = "A" if a > b else "B" if a < b else "Equal"
    print(result)

    # Structural pattern matching requires Python 3.10+.
    number = 10
    match number:
        case 0:
            print("Zero")
        case 10:
            print("Ten")
        case _ if number > 0:
            print("Positive number other than ten")
        case _:
            print("Negative number")


# =============================================================================
# 5. LOOPS, RANGE, BREAK, CONTINUE AND LOOP-ELSE
# =============================================================================

def loops_demo() -> None:
    values = [1, 2, 34, 47, 54, 67, 45, 30, 75]

    for value in values:
        if value < 50:
            print(value)

    for character in "TusharAnnam":
        print(character)
        if character == "A":
            print("Found A")

    for number in range(5):       # 0 through 4
        print(number)
    for number in range(1, 5):    # 1 through 4
        print(number)
    for number in range(1, 20, 6):
        print(number)

    # while loop.
    counter = 1
    while counter <= 5:
        print(counter)
        counter += 1

    # break exits the loop.
    for value in values:
        print(value)
        if value == 54:
            break

    # continue skips the current iteration.
    for value in values:
        if value == 54:
            continue
        print(value)

    # for-else runs only if the loop finishes without break.
    for number in range(1, 5):
        print(number)
    else:
        print("for loop completed without break")

    counter = 5
    while counter < 8:
        print(counter)
        counter += 1
    else:
        print("while loop completed without break")

    # Python has no native do-while syntax. This pattern executes at least once.
    counter = 1
    while True:
        print(counter)
        counter += 1
        if counter >= 4:
            break


# =============================================================================
# 6. COLLECTIONS: LIST, TUPLE, SET AND DICTIONARY
# =============================================================================

def lists_demo() -> None:
    numbers = [1, 2, 3, 4, 5]
    print(numbers[0], numbers[-1], numbers[-2])
    print(numbers[0:3], numbers[:], numbers[1:5:2])

    numbers.append(6)
    numbers.insert(0, -1)
    numbers.remove(3)
    print(2 in numbers)
    print(numbers)
    print(len(numbers))

    numbers_copy = numbers.copy()
    numbers_copy.reverse()
    print(numbers_copy)

    sortable = [12, 23, 1, 2, 4, 2, 6]
    sortable.sort()
    print(sortable)
    sortable.sort(reverse=True)
    print(sortable)
    print(sortable.index(23), sortable.count(2))

    # Lists are mutable; they can contain mixed data types.
    mixed = ["Tushar Annam", 92, 89, 75.1, True]
    mixed[0] = "Hello there"
    mixed[1:3] = ["orange", "guava"]
    mixed.insert(3, "third")
    mixed.append("last")
    print(mixed)

    left = [1, 2]
    right = [3, 4]
    print(left + right)  # new list
    left.extend(right)   # changes left
    print(left)

    # List comprehension.
    fruits = ["apple", "banana", "kiwi", "grapes"]
    fruits_with_a = [fruit for fruit in fruits if "a" in fruit]
    squares = [number ** 2 for number in range(1, 6)]
    print(fruits_with_a, squares)


def tuples_demo() -> None:
    values = (1, 2, 3, "Tushar", True, 2)
    print(values, type(values), values[2], len(values))
    print(values.count(2), values.index(3))
    one_item_tuple = (27,)
    print(type(one_item_tuple))

    # Tuples are immutable. Convert to a list to make changes.
    temporary = list(values)
    temporary.append("new item")
    temporary[0] = 500
    changed_tuple = tuple(temporary)
    print(changed_tuple)

    another_tuple = (10, 20)
    print(values + another_tuple)


def sets_demo() -> None:
    # Sets are unordered collections of unique values.
    first = {2, 3, 5, 5, "Tushar", 6}
    second = {4, 5, 6, 7, 8}
    print(first, type(first))
    print(first.union(second))
    print(first.intersection(second))
    print(first.difference(second))
    print(first.symmetric_difference(second))
    print(first.isdisjoint(second))
    print(first.issuperset(second))
    print(first.issubset(second))

    first.add("Python")
    first.discard(999)  # no error if missing
    first.remove(2)     # raises KeyError if missing
    print(first)

    first.clear()
    print(first)

    empty_dictionary = {}
    empty_set = set()
    print(type(empty_dictionary), type(empty_set))

    # update() changes the set in place and returns None.
    set_a = {1, 2, 3}
    set_b = {3, 4, 5}
    set_a.update(set_b)
    print(set_a)


def dictionaries_demo() -> None:
    person = {
        "name": "Tushar",
        "age": 28,
        "vehicle": "motorcycle",
        "eligible": True,
        "fruits": ["orange", "apple", "banana"],
    }
    print(person, len(person), type(person))
    print(person["name"])
    print(person.get("vehicle"))
    print(person.get("missing_key"))  # None if key is absent

    person["vehicle"] = "car"
    person.update({"name": "TUSHAR"})
    person["colour"] = "Black"
    print(person)

    print(person.keys())
    print(person.values())
    print(person.items())

    for key, value in person.items():
        print(f"The value for key {key} is {value}")

    person.pop("vehicle")
    print(person)

    employee = {12: 45, 34: 34, 6: 78}
    employee.update({223: 56, 887: 23})
    employee.pop(6)
    print(employee)
    employee.clear()
    print(employee)


# =============================================================================
# 7. FUNCTIONS, DOCSTRINGS, ARGUMENTS, RECURSION AND SCOPE
# =============================================================================

def greet() -> str:
    """Print a greeting and return a short status string."""
    print("Hello!")
    return "success"


def greet_person(name: str, greeting: str = "Hello") -> str:
    return f"{greeting}, {name}!"


def add_numbers(*args: float) -> float:
    """Accept any number of positional arguments."""
    return sum(args)


def show_profile(**kwargs: Any) -> None:
    """Accept keyword arguments as a dictionary."""
    for key, value in kwargs.items():
        print(f"{key}: {value}")


def factorial(number: int) -> int:
    """Return n! using recursion."""
    if number < 0:
        raise ValueError("Factorial is not defined for negative integers.")
    if number in (0, 1):
        return 1
    return number * factorial(number - 1)


def fibonacci(number: int) -> int:
    """Return the number at index n in the Fibonacci sequence."""
    if number < 0:
        raise ValueError("Index must be non-negative.")
    if number <= 1:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


def functions_demo() -> None:
    print(greet())
    print(greet_person("Tushar"))
    print(greet_person("Tushar", "Good morning"))
    print(add_numbers(10, 20, 30, 40))
    show_profile(name="Tushar", role="Data Engineer")
    print(factorial(5), fibonacci(10))
    print(factorial.__doc__)

    # Functions can be passed as arguments.
    def apply_function(function, value):
        return function(value) + 6

    def cube(number):
        return number ** 3

    print(apply_function(cube, 2))

    # Local and global variables.
    global_value = "global"

    def scope_example():
        local_value = "local"
        print(global_value, local_value)

    scope_example()
    # local_value is not available outside scope_example().


# =============================================================================
# 8. LAMBDA, MAP, FILTER AND REDUCE
# =============================================================================

def functional_tools_demo() -> None:
    cube = lambda number: number ** 3
    square = lambda number: number ** 2
    average = lambda a, b, c: (a + b + c) / 3

    numbers = [2, 3, 4, 5, 6]
    print(cube(5), square(5), average(10, 20, 30))

    # map() applies a function to every element.
    cubes = list(map(cube, numbers))
    squares = list(map(square, numbers))
    print(cubes, squares)

    # filter() retains elements for which the predicate is True.
    greater_than_four = list(filter(lambda number: number > 4, numbers))
    print(greater_than_four)

    # reduce() combines the sequence into one result.
    total = reduce(lambda x, y: x + y, numbers)
    print(total)


# =============================================================================
# 9. IDENTITY (is) VS EQUALITY (==), ENUMERATE
# =============================================================================

def identity_and_iteration_demo() -> None:
    first = [1, 4, 23]
    second = [1, 4, 23]
    print(first == second)  # same values
    print(first is second)  # different objects

    number_a = 10
    number_b = 10
    print(number_a == number_b)
    print(number_a is number_b)  # identity behavior for immutable objects is implementation-dependent

    fruits = ["apple", "banana", "mango"]
    for index, fruit in enumerate(fruits):
        print(index, fruit)

    for index, fruit in enumerate(fruits, start=1):
        print(index, fruit)


# =============================================================================
# 10. EXCEPTION HANDLING
# =============================================================================

def exceptions_demo() -> None:
    try:
        number = int("10")
        print(100 / number)
    except ValueError as error:
        print(f"Invalid number: {error}")
    except ZeroDivisionError as error:
        print(f"Cannot divide by zero: {error}")
    except Exception as error:
        print(f"Unexpected error: {error}")
    else:
        print("No exception occurred.")
    finally:
        print("This block always executes.")

    values = [1, 2, 3]
    try:
        print(values[9])
    except IndexError as error:
        print(f"Invalid index: {error}")

    # Raise an exception when an input violates a rule.
    def validate_age(age: int) -> None:
        if not 0 <= age <= 120:
            raise ValueError("Age must be between 0 and 120.")

    try:
        validate_age(28)
    except ValueError as error:
        print(error)


# =============================================================================
# 11. MODULES, IMPORTS, __name__, PIP AND VIRTUAL ENVIRONMENTS
# =============================================================================

def modules_demo() -> None:
    print(math.sqrt(2))
    print(math.pi)
    print(dir(math)[:10])

    # Equivalent import style:
    from math import sqrt, pi
    print(sqrt(9), pi)

    # A user-created module can be imported when its .py file is on sys.path.
    # Example:
    # from my_module import welcome, value
    # welcome()
    # print(value)

    # if __name__ == "__main__": is used to run code only when the file
    # is executed directly, not when it is imported.
    print(__name__)


"""
Virtual environment commands (run in a terminal, not inside Python):

Windows:
    py -m venv .venv
    .venv\\Scripts\\Activate.ps1
    deactivate

Linux/macOS:
    python3 -m venv .venv
    source .venv/bin/activate
    deactivate

Packages:
    python -m pip install package_name
    python -m pip freeze
    python -m pip freeze > requirements.txt
    python -m pip install -r requirements.txt

pip is Python's package installer. Examples of commonly used third-party
packages include NumPy, pandas and SciPy.
"""


# =============================================================================
# 12. FILE INPUT/OUTPUT, PATHS AND PICKLING
# =============================================================================

def file_handling_demo(directory: str = "python_notes_output") -> None:
    """Demonstrate file modes in a dedicated output folder."""
    folder = Path(directory)
    folder.mkdir(exist_ok=True)
    file_path = folder / "sample.txt"

    # "w" creates or overwrites; "a" appends; "r" reads; "x" creates only.
    with file_path.open("w", encoding="utf-8") as file:
        file.write("First line\nSecond line\nThird line\n")

    with file_path.open("a", encoding="utf-8") as file:
        file.write("Appended line\n")

    with file_path.open("r", encoding="utf-8") as file:
        print(file.read())

    with file_path.open("r", encoding="utf-8") as file:
        print(file.readline())
        print(file.readlines())

    with file_path.open("r", encoding="utf-8") as file:
        print("Initial position:", file.tell())
        file.seek(5)
        print("Position after seek:", file.tell())
        print("Next 10 characters:", file.read(10))

    # writelines() writes strings as-is; include newline characters yourself.
    lines = ["Line A\n", "Line B\n", "Line C\n"]
    lines_path = folder / "lines.txt"
    with lines_path.open("w", encoding="utf-8") as file:
        file.writelines(lines)

    # truncate() changes file length. Demonstrated on a separate file.
    truncate_path = folder / "truncate.txt"
    with truncate_path.open("w", encoding="utf-8") as file:
        file.write("0123456789")
        file.truncate(5)

    # Pickle serializes Python objects to binary files.
    data = {"name": "Tushar", "scores": [90, 95, 88]}
    pickle_path = folder / "data.pkl"
    with pickle_path.open("wb") as file:
        pickle.dump(data, file)
    with pickle_path.open("rb") as file:
        restored_data = pickle.load(file)
    print(restored_data)

    # os.remove(file_path) deletes a file. It is intentionally not called here.
    # Use Path.unlink() only when you explicitly intend to delete a file.


# =============================================================================
# 13. OS MODULE AND DIRECTORY OPERATIONS
# =============================================================================

def os_module_demo() -> None:
    print("Current working directory:", os.getcwd())
    print("Directory entries:", os.listdir(".")[:10])

    # Safer path construction:
    sample_folder = Path("python_notes_output") / "subfolder"
    sample_folder.mkdir(parents=True, exist_ok=True)

    # Rename example (uncomment only after creating the source file):
    # os.rename("old_name.txt", "new_name.txt")

    # Directory renaming/deletion examples are intentionally omitted from
    # automatic execution to avoid changing or deleting user data.


# =============================================================================
# 14. CLASSES, OBJECTS, CONSTRUCTORS AND VARIABLES
# =============================================================================

class Person:
    """Simple class demonstrating class and instance attributes."""

    species = "Human"  # class variable shared by instances

    def __init__(self, name: str, occupation: str, age: int):
        self.name = name
        self.occupation = occupation
        self.age = age  # instance variables are specific to each object

    def info(self) -> str:
        return f"{self.name} is a {self.age}-year-old {self.occupation}."


class Department:
    def __init__(self, department_id: int, name: str, strength: int):
        self.department_id = department_id
        self.name = name
        self.strength = strength

    def info(self) -> None:
        print(
            f"Department ID: {self.department_id}, "
            f"Name: {self.name}, Strength: {self.strength}"
        )


class Employee:
    company = "Example Enterprise"

    def __init__(self, name: str, salary: int):
        self.name = name
        self.salary = salary

    def info(self) -> None:
        print(f"{self.name} works at {self.company}.")

    @classmethod
    def change_company(cls, new_company: str) -> None:
        cls.company = new_company

    @classmethod
    def from_string(cls, record: str):
        name, salary = record.split("-")
        return cls(name, int(salary))

    @staticmethod
    def add(a: int, b: int) -> int:
        return a + b


def classes_demo() -> None:
    person = Person("Tushar", "Data Engineer", 28)
    print(person.name, person.species, person.info())

    department = Department(1, "IT", 100)
    department.info()

    employee = Employee("Tushar", 10000)
    employee.info()
    print(Employee.add(5, 10))

    another_employee = Employee.from_string("Aman-12000")
    another_employee.info()
    Employee.change_company("Example Technologies")
    employee.info()


# =============================================================================
# 15. DECORATORS, *args AND **kwargs
# =============================================================================

def greeting_decorator(function):
    """Wrap a function with messages before and after its execution."""
    def wrapper(*args, **kwargs):
        print("Good morning")
        result = function(*args, **kwargs)
        print("Have a good day!")
        return result
    return wrapper


@greeting_decorator
def decorated_add(a: int, b: int, c: int = 0) -> int:
    return a + b + c


def decorators_demo() -> None:
    print(decorated_add(10, 20, c=30))


# =============================================================================
# 16. PROPERTIES (GETTERS AND SETTERS), ACCESS CONVENTIONS
# =============================================================================

class Temperature:
    def __init__(self, celsius: float):
        self._celsius = celsius  # single underscore: non-public convention

    @property
    def celsius(self) -> float:
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        if value < -273.15:
            raise ValueError("Temperature cannot be below absolute zero.")
        self._celsius = value


class PrivateExample:
    def __init__(self):
        self.public_value = "public"
        self._internal_value = "internal by convention"
        self.__private_value = "name-mangled"

    def private_value(self) -> str:
        return self.__private_value


def properties_and_access_demo() -> None:
    temperature = Temperature(25)
    print(temperature.celsius)
    temperature.celsius = 30
    print(temperature.celsius)

    example = PrivateExample()
    print(example.public_value, example._internal_value)
    print(example.private_value())
    # Name-mangled access exists, but is not recommended:
    # print(example._PrivateExample__private_value)


# =============================================================================
# 17. INHERITANCE, SUPER(), OVERRIDING AND MRO
# =============================================================================

class Animal:
    def __init__(self, name: str):
        self.name = name

    def sound(self) -> str:
        return f"{self.name} makes a sound."


class Cat(Animal):
    def sound(self) -> str:
        return f"{super().sound()} Meow!"


class Shape:
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class CircleLikeShape(Shape):
    """Example of overriding a method and reusing a parent implementation."""

    def area(self) -> float:
        return math.pi * super().area()


class Worker:
    def __init__(self, name: str):
        self.name = name


class Dancer:
    def __init__(self, dance: str):
        self.dance = dance

    def show_dance(self) -> str:
        return f"Dance: {self.dance}"


class WorkerDancer(Worker, Dancer):
    def __init__(self, name: str, dance: str):
        Worker.__init__(self, name)
        Dancer.__init__(self, dance)


class LivingThing:
    def __init__(self, name: str, species: str):
        self.name = name
        self.species = species

    def details(self) -> str:
        return f"Name: {self.name}, Species: {self.species}"


class Dog(LivingThing):
    def __init__(self, name: str, breed: str):
        super().__init__(name, "Dog")
        self.breed = breed

    def details(self) -> str:
        return f"{super().details()}, Breed: {self.breed}"


class GoldenRetriever(Dog):
    def __init__(self, name: str, colour: str):
        super().__init__(name, "Golden Retriever")
        self.colour = colour

    def details(self) -> str:
        return f"{super().details()}, Colour: {self.colour}"


def inheritance_demo() -> None:
    cat = Cat("Milo")
    print(cat.sound())

    rectangle = Shape(10, 20)
    circle_like = CircleLikeShape(2, 3)
    print(rectangle.area(), circle_like.area())

    worker_dancer = WorkerDancer("Shivani", "Kathak")
    print(worker_dancer.name, worker_dancer.show_dance())
    print(WorkerDancer.mro())

    dog = GoldenRetriever("Buddy", "Black")
    print(dog.details())


# =============================================================================
# 18. DUNDER METHODS AND OPERATOR OVERLOADING
# =============================================================================

class EmployeeRecord:
    def __init__(self, name: str):
        self.name = name

    def __len__(self) -> int:
        return len(self.name)

    def __str__(self) -> str:
        return f"Employee: {self.name}"

    def __repr__(self) -> str:
        return f"EmployeeRecord(name={self.name!r})"

    def __call__(self, *args, **kwargs) -> None:
        print("Object called with:", args, kwargs)


class NumberBox:
    def __init__(self, value: int):
        self.value = value

    def __add__(self, other: "NumberBox") -> "NumberBox":
        return NumberBox(self.value + other.value)

    def __repr__(self) -> str:
        return f"NumberBox({self.value})"


def dunder_and_operator_demo() -> None:
    record = EmployeeRecord("Joy")
    print(len(record))
    print(record)
    print(repr(record))
    record("Tushar", "Aman", age=28)

    first = NumberBox(5)
    second = NumberBox(10)
    print(first + second)


# =============================================================================
# 19. SMALL PRACTICE EXERCISES FROM THE NOTES
# =============================================================================

def weight_converter(weight: float, unit: str) -> float:
    """Convert kg to pounds (K) or pounds to kg (L), using 1 kg ~= 2.20462 lb."""
    unit = unit.upper()
    if unit == "K":
        return weight * 2.20462
    if unit == "L":
        return weight / 2.20462
    raise ValueError("Unit must be K (kilograms) or L (pounds).")


def snake_water_gun(user_choice: int, computer_choice: int) -> int:
    """
    Choices: 0 = snake, 1 = water, 2 = gun.
    Returns 0 for draw, 1 for user win, -1 for user loss.
    """
    if user_choice not in (0, 1, 2) or computer_choice not in (0, 1, 2):
        raise ValueError("Choices must be 0, 1 or 2.")
    if user_choice == computer_choice:
        return 0
    winning_pairs = {(0, 1), (1, 2), (2, 0)}
    return 1 if (user_choice, computer_choice) in winning_pairs else -1


class Library:
    """Track books with an instance-level list and derived count."""

    def __init__(self):
        self.books: list[str] = []

    def add_book(self, name: str) -> None:
        self.books.append(name)

    @property
    def number_of_books(self) -> int:
        return len(self.books)


def practice_demo() -> None:
    print(weight_converter(10, "K"))
    print(snake_water_gun(0, 1))

    library = Library()
    for title in ("Maths", "Biology", "Physics", "Chemistry"):
        library.add_book(title)
    print(library.books, library.number_of_books)


# =============================================================================
# 20. COMMON PYTHON ERRORS (REFERENCE)
# =============================================================================

"""
Common exceptions covered in the source notes:

SyntaxError          - invalid Python syntax.
IndexError           - sequence index is outside its valid range.
ModuleNotFoundError  - an imported module cannot be found.
KeyError             - dictionary key does not exist.
ImportError          - requested name cannot be imported from a module.
StopIteration        - iterator has no further items.
TypeError            - operation/function used with an inappropriate type.
ValueError           - correct type, but value is invalid (e.g. int("xyz")).
NameError            - a name/variable is not defined.
ZeroDivisionError    - division or modulo by zero.
KeyboardInterrupt    - user interrupts execution, commonly Ctrl+C.

Useful examples:
    int("xyz")             # ValueError
    [1, 2, 3][5]            # IndexError
    {"name": "A"}["age"]    # KeyError
    10 / 0                  # ZeroDivisionError
    "123" + 456             # TypeError

Other topics represented in the source notes:
- input() returns str; use int(), float(), str(), bool() for conversion.
- list is ordered and mutable; tuple is ordered and immutable.
- set stores unique elements; dictionary maps unique keys to values.
- strings are immutable sequences.
- range(start, stop, step) excludes stop.
- enumerate(iterable, start=0) yields index/value pairs.
- map, filter and reduce accept functions; reduce comes from functools.
- == compares values; is compares object identity.
- __init__ initializes instances; self refers to the current instance.
- @staticmethod does not receive self or cls automatically.
- @classmethod receives the class as cls.
- @property provides attribute-style access with getter/setter methods.
- super() delegates to the method resolution order.
- Python uses naming conventions/name mangling rather than strict access modifiers.
- Pickle is for Python object serialization; only unpickle trusted data.
"""


def main() -> None:
    """Run selected demonstrations. Comment/uncomment sections as desired."""
    basics_demo()
    operators_demo()
    strings_demo()
    conditionals_demo()
    loops_demo()
    lists_demo()
    tuples_demo()
    sets_demo()
    dictionaries_demo()
    functions_demo()
    functional_tools_demo()
    identity_and_iteration_demo()
    exceptions_demo()
    modules_demo()
    file_handling_demo()
    os_module_demo()
    classes_demo()
    decorators_demo()
    properties_and_access_demo()
    inheritance_demo()
    dunder_and_operator_demo()
    practice_demo()


if __name__ == "__main__":
    main()
