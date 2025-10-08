'''
1.) What is Object Interning in Python?
Ans.) Python reuses some immutable objects (like small integers -5 to 256 and certain strings) to save memory.
This means that is (which checks object identity) may behave unexpectedly.
Example.)
a = 256
b = 256
print(a is b)  # True (Same object due to interning)

x = 1000
y = 1000
print(x is y)  # False (Different objects)
'''

"""
2.)What is Chained Comparisons?
Ans.)Python allows chained comparisons like a < b < c, which are equivalent to a < b and b < c.
Example.)
x = 5
print(1 < x < 10)  # True
print(1 < x > 10)  # False
"""

'''
4.) Waht is += and Mutable Objects?
Ans.) The += operator modifies a mutable object in-place instead of creating a new one.
Example.)
lst1 = [1, 2, 3]
lst2 = lst1
lst2 += [4]  # Same object modified
print(lst1)  # Output: [1, 2, 3, 4]
#instead we use this
lst1 = [1, 2, 3]
lst2 = lst1 + [4]  # New list created
print(lst1)  # Output: [1, 2, 3]
'''

"""
5.) Boolean Evaluation of Empty Values
Ans.)Empty sequences ([], {}, ''), 0, and None evaluate to False in Boolean contexts.
Example.)
print(bool([]))   # False
print(bool(""))   # False
print(bool(0))    # False
"""

'''
6.) None vs. False
Ans.) None is not the same as False, but it evaluates as False in boolean expressions.
Example.)
print(None == False)  # False
print(None == None)   # True
print(bool(None))     # False
'''

"""
7.) Tuple Unpacking with *
Ans.) The * operator can be used to unpack elements in a tuple or list.
Example.)
a, *b, c = [1, 2, 3, 4, 5]
print(a)  # 1
print(b)  # [2, 3, 4]
print(c)  # 5
"""

'''
8.) or and and Short-Circuiting
Ans.)or returns the first truthy value (or the last value if all are false).
AND returns the last truthy value (or the first falsy one).
Example.)
print(10 or "Hello")  # 10
print(0 or "Hello")  # 'Hello'
print([] or 5)       # 5
print(10 and "Python")  # "Python"
print("" and 5)         # "" (first falsy value)
'''

"""
9.) Floating-Point Precision Issue
Ans.) Floating-point arithmetic is not always precise due to binary representation.
Example.)
print(0.1 + 0.2 == 0.3)  # False 😱
print(0.1 + 0.2)  # 0.30000000000000004
#instead of this we use
import math
print(math.isclose(0.1 + 0.2, 0.3))  # True
"""

'''
10.) Mutable Default Arguments
Ans.)In Python, default arguments are evaluated only once when the function is defined.
If a mutable object (like a list or dictionary) is used as a default argument, it will persist across function calls, leading to unintended behavior.
Example.)
def add_item(item, my_list=[]):
    my_list.append(item)
    return my_list
print(add_item(1))  # Output: [1]
print(add_item(2))  # Output: [1, 2]  (Unexpected behavior!)
#instead we us this
def add_item(item, my_list=None):
    if my_list is None:
        my_list = []
    my_list.append(item)
    return my_list
print(add_item(1))  # Output: [1]
print(add_item(2))  # Output: [2]
'''

"""
11.) The del Statement Doesn’t Delete Objects
Ans.)del removes references to an object, but it does not delete the object itself if there are other references.
Python's garbage collector deletes an object only when all references are gone.
Example.)
x = [1, 2, 3]
y = x  # y points to the same list as x
del x  # Deletes reference x, but the list still exists via y
print(y)  # Output: [1, 2, 3]
"""

"""
11.) The del Statement Doesn’t Delete Objects
Ans.) del removes references to an object, but it does not delete the object itself if there are other references.
Python's garbage collector deletes an object only when all references are gone.
Example.)
x = [1, 2, 3]
y = x  # y points to the same list as x
del x  # Deletes reference x, but the list still exists via y
print(y)  # Output: [1, 2, 3]
"""

"""
12.) list *= n Modifies the Original List
Ans.) The *= n operator modifies a list in place, meaning it doesn’t create a new list.
Example.)
lst = [1, 2]
lst *= 2  # In-place modification
print(lst)  # Output: [1, 2, 1, 2]
"""

"""
13.) Mutable Keys in Dictionaries
Ans.) Keys in a dictionary must be immutable (int, str, tuple, etc.).
Lists and sets cannot be dictionary keys because they are mutable.
Example.)
d = {}
d[[1, 2, 3]] = "Oops!"  # TypeError: unhashable type: 'list'
"""

"""
14.) None is a Singleton
Ans.) There is only one None object in Python, and it is globally shared.
Example.)
x = None
y = None
print(x is y)  # True
"""

"""
15.) Function Arguments Are Passed by Object Reference
Ans.) Mutable objects (like lists, dictionaries) can be modified inside a function.
Immutable objects (like integers, strings) cannot.
Example.)
def modify(lst):
    lst.append(4)
my_list = [1, 2, 3]
modify(my_list)
print(my_list)  # Output: [1, 2, 3, 4] (modified!)
"""

"""
16.) += on Strings and Lists Works Differently
Ans.) Strings are immutable, so += creates a new string.
Lists are mutable, so += modifies the original list.
Example.)
s = "Hello"
s += " World"
print(s)  # Output: "Hello World"
lst = [1, 2, 3]
lst += [4, 5]
print(lst)  # Output: [1, 2, 3, 4, 5]
"""

"""
17.) The Mystery of setdefault()
Ans.) dict.setdefault(key, default) returns the value of key if it exists, otherwise sets key to default and returns it.
Example.)
d = {"a": 1}
x = d.setdefault("b", 2)
print(d)  # Output: {'a': 1, 'b': 2}
print(x)  # Output: 2
"""

"""
18.) Python’s -0 is Just 0
Ans.) Python does not differentiate between 0 and -0 like some other languages do.
Example.)
x = -0
print(x)  # Output: 0
print(x == 0)  # True
"""

"""
19.) zip() to Pair Elements from Multiple Lists
Ans.) zip(iterable1, iterable2, ...) pairs corresponding elements together.
Example.)
names = ["Alice", "Bob"]
ages = [25, 30]
pairs = zip(names, ages)
print(list(pairs))  # Output: [('Alice', 25), ('Bob', 30)]
"""

"""
20.) Using Counter from collections to Count Elements
Ans.) collections.Counter quickly counts occurrences in a list.
Example.)
from collections import Counter
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
count = Counter(words)
print(count)  # Output: {'apple': 3, 'banana': 2, 'orange': 1}
"""

"""
21.) Dictionary Merging Using |= (Python 3.9+)
Ans.) Python 3.9+ allows merging dictionaries using |= (update operator).
Example.)
d1 = {"a": 1, "b": 2}
d2 = {"b": 99, "c": 3}
d1 |= d2
print(d1)  # Output: {'a': 1, 'b': 99, 'c': 3}
"""

"""
22.) Negative Indexing in Lists
Ans.) Python allows negative indexing, where -1 refers to the last element.
Example.)
lst = [10, 20, 30, 40]
print(lst[-1])  # Output: 40
print(lst[-2])  # Output: 30
"""

"""
23.) Single-Element Tuples Need a Comma
Ans.) A tuple with one element must have a trailing comma, otherwise, it is just a value.
Example.)
t1 = (42)    # Not a tuple!
t2 = (42,)   # Tuple
print(type(t1))  # Output: <class 'int'>
print(type(t2))  # Output: <class 'tuple'>
"""

"""
24.) enumerate() for Better Looping
Ans.) enumerate(iterable, start=0) provides index and value in a loop.
Example.)
names = ["Alice", "Bob", "Charlie"]
for index, name in enumerate(names, start=1):
    print(index, name)
# Output:
# 1 Alice
# 2 Bob
# 3 Charlie
"""

"""
25.) String .join() Is Faster Than Looping
Ans.) Instead of using + to concatenate strings in a loop, use ''.join(iterable), which is much faster.
Example.)
words = ["Hello", "World", "Python"]
sentence = " ".join(words)
print(sentence)  # Output: "Hello World Python"
"""

"""
26.) The __name__ == "__main__" Trick
Ans.) When a script is run directly, __name__ is "__main__". If the script is imported, __name__ is its filename.
Example.)
if __name__ == "__main__":
    print("This script is running directly")
else:
    print("This script is imported")
"""

"""
27.) any() and all() Short-Circuiting
Ans.) any(iterable) returns True if at least one element is truthy.
all(iterable) returns True only if all elements are truthy.
Example.)
print(any([0, False, None, 1]))  # True (Stops at 1)
print(all([1, True, "Hello"]))   # True (All are truthy)
print(all([1, 0, "Hello"]))      # False (Stops at 0)
"""

"""
28.) copy.copy() vs. copy.deepcopy()
Ans.) copy.copy() creates a shallow copy, meaning nested objects are shared.
copy.deepcopy() creates a deep copy, meaning all nested objects are duplicated.
Example.)
import copy
lst1 = [[1, 2], [3, 4]]
lst2 = copy.copy(lst1)  # Shallow copy
lst3 = copy.deepcopy(lst1)  # Deep copy
lst1[0][0] = 99  # Modify original list
print(lst2)  # Output: [[99, 2], [3, 4]] (Shallow copy affected)
print(lst3)  # Output: [[1, 2], [3, 4]] (Deep copy unchanged)
"""

"""
29.) reversed() vs. [::-1]
Ans.) reversed() returns an iterator, while [::-1] creates a new reversed object.
Example.)
lst = [1, 2, 3]
print(lst[::-1])  # Output: [3, 2, 1]
print(list(reversed(lst)))  # Output: [3, 2, 1]
"""

"""
30.) Using Counter from collections to Count Elements
Ans.) collections.Counter quickly counts occurrences in a list.
Example.)
from collections import Counter
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
count = Counter(words)
print(count)  # Output: {'apple': 3, 'banana': 2, 'orange': 1}
"""

"""
31.) Function (Standalone Function)
Ans.) A function is a reusable block of code that does not belong to any class or object. 
It can accept parameters and return values.
Example.)
def greet(name):
    return f"Hello, {name}!"
print(greet("Alice"))  # Output: Hello, Alice!


32.) Method (Function Inside a Class)
Ans.) A method is a function defined inside a class that operates on instance or class variables. 
It must be called on an object (instance method) or a class (class/static method).

Example.)
class Person:
    def __init__(self, name):
        self.name = name  # Instance attribute

    def greet(self):  # Instance method
        return f"Hello, {self.name}!"

obj = Person("Bob")
print(obj.greet())  # Output: Hello, Bob!


33.) Property (Getter and Setter)
Ans.) A property is a special method that allows controlled access to an attribute. 
It enables defining getter, setter, and deleter methods while keeping attribute-like access.

Example.)
class Person:
    def __init__(self, name):
        self._name = name  # Private convention (_name)

    @property
    def name(self):  # Getter method
        return self._name

    @name.setter
    def name(self, new_name):  # Setter method
        if not isinstance(new_name, str):
            raise ValueError("Name must be a string")
        self._name = new_name

person = Person("Charlie")
print(person.name)  # Accessing as an attribute: Output -> Charlie

person.name = "Dave"  # Using setter
print(person.name)  # Output -> Dave
"""

"""
34.) Class Method vs Static Method
Ans.) A `@classmethod` takes `cls` as the first parameter and can modify class-level attributes. 
A `@staticmethod` does not take `self` or `cls` and behaves like a regular function inside a class.

Example.)
class Example:
    class_var = "Class Variable"

    @classmethod
    def class_method(cls):
        return cls.class_var

    @staticmethod
    def static_method():
        return "Static Method"

print(Example.class_method())  # Output: Class Variable
print(Example.static_method())  # Output: Static Method


35.) Inheritance and super()
Ans.) Inheritance allows a class to acquire properties and methods of another class. 
`super()` is used to call methods from the parent class.

Example.)
class Parent:
    def show(self):
        return "Parent Class"

class Child(Parent):
    def show(self):
        return super().show() + " -> Child Class"

obj = Child()
print(obj.show())  # Output: Parent Class -> Child Class


36.) __slots__ to Save Memory
Ans.) `__slots__` is used to restrict dynamic creation of instance attributes, saving memory.

Example.)
class Person:
    __slots__ = ['name', 'age']

p = Person()
p.name = "Alice"
p.age = 25
# p.address = "NY"  # AttributeError: 'Person' object has no attribute 'address'


37.) Using @property as a Decorator
Ans.) The `@property` decorator allows a method to be accessed like an attribute.

Example.)
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

obj = Person("Bob")
print(obj.name)  # Output: Bob


38.) Difference Between threading and multiprocessing
Ans.) `threading` allows multiple threads within a process, but due to the **Global Interpreter Lock (GIL)**, 
only one thread executes Python bytecode at a time. `multiprocessing` creates separate processes, bypassing the GIL.

Example.)
import threading, multiprocessing

def task():
    print("Task executed")

t = threading.Thread(target=task)
p = multiprocessing.Process(target=task)

t.start()  # Thread-based execution
p.start()  # Process-based execution


39.) Using asyncio for Asynchronous Tasks
Ans.) `asyncio` is used for concurrent execution of I/O-bound tasks.

Example.)
import asyncio

async def greet():
    await asyncio.sleep(1)
    print("Hello, Async!")

asyncio.run(greet())  # Output: Hello, Async! (after 1 sec)


40.) itertools for Infinite Iterators
Ans.) The `itertools` module provides efficient looping utilities.

Example.)
from itertools import cycle

colors = cycle(["Red", "Green", "Blue"])
print(next(colors))  # Output: Red
print(next(colors))  # Output: Green


41.) functools.lru_cache for Function Caching
Ans.) `functools.lru_cache()` caches function calls to improve performance.

Example.)
from functools import lru_cache

@lru_cache(maxsize=3)
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(10))  # Output: 55 (cached calls improve speed)


42.) Using Context Managers (`with open()`)
Ans.) The `with` statement ensures files are closed properly, even if an error occurs.

Example.)
with open("file.txt", "w") as f:
    f.write("Hello, World!")

# No need to manually close the file


43.) Creating Custom Exceptions
Ans.) Custom exceptions allow defining meaningful errors in a program.

Example.)
class CustomError(Exception):
    pass

try:
    raise CustomError("Something went wrong!")
except CustomError as e:
    print(e)  # Output: Something went wrong!


44.) Difference Between Shallow Copy and Deep Copy
Ans.) `copy.copy()` creates a shallow copy (references inner objects), whereas `copy.deepcopy()` creates a deep copy (fully independent copy).

Example.)
import copy

list1 = [[1, 2], [3, 4]]
shallow = copy.copy(list1)
deep = copy.deepcopy(list1)

list1[0][0] = 99
print(shallow[0][0])  # Output: 99 (shallow copy affected)
print(deep[0][0])  # Output: 1 (deep copy unaffected)


45.) Sorting a List of Tuples by Second Value
Ans.) `sorted()` with `lambda` allows custom sorting.

Example.)
data = [(1, 'B'), (3, 'A'), (2, 'C')]
sorted_data = sorted(data, key=lambda x: x[1])

print(sorted_data)  # Output: [(3, 'A'), (1, 'B'), (2, 'C')]


46.) Finding the Most Frequent Element Using collections.Counter
Ans.) `Counter.most_common(1)` returns the most frequent element.

Example.)
from collections import Counter

nums = [1, 2, 2, 3, 3, 3, 4]
counter = Counter(nums)

print(counter.most_common(1))  # Output: [(3, 3)] (3 appears 3 times)


47.) Using heapq to Find the K Smallest Elements
Ans.) `heapq.nsmallest(k, iterable)` finds the smallest `k` elements efficiently.

Example.)
import heapq

nums = [10, 3, 5, 8, 2]
print(heapq.nsmallest(2, nums))  # Output: [2, 3]


48.) Using defaultdict to Handle Missing Keys in Dict
Ans.) `collections.defaultdict` assigns a default value to missing keys.

Example.)
from collections import defaultdict

d = defaultdict(int)
d["a"] += 1

print(d["a"])  # Output: 1
print(d["b"])  # Output: 0 (default value for missing key)


49.) Generator Expressions for Memory-Efficient Iteration
Ans.) Instead of storing a list in memory, use a generator.

Example.)
gen = (x * 2 for x in range(5))

print(next(gen))  # Output: 0
print(next(gen))  # Output: 2


50.) Using yield for Lazy Evaluation
Ans.) `yield` allows a function to return a sequence lazily, saving memory.
Example.)
def countdown(n):
    while n > 0:
        yield n
        n -= 1
for num in countdown(3):
    print(num)  # Output: 3 2 1

51.) Using enumerate() for Indexed Looping
Ans.) `enumerate()` provides an index while looping.
Example.)
data = ["a", "b", "c"]
for index, value in enumerate(data):
    print(index, value)
# Output:
# 0 a
# 1 b
# 2 c

52.) Reversing a List Without Modifying the Original
Ans.) `reversed()` returns a reverse iterator, unlike `list[::-1]` which creates a copy.
Example.)
nums = [1, 2, 3]
rev = list(reversed(nums))
print(rev)  # Output: [3, 2, 1]
print(nums)  # Output: [1, 2, 3] (original remains unchanged)
"""