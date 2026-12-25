import sys
import mathutils
from mathutils import square
from mathutils import PI_APPROX as PI
from abc import ABC, abstractmethod


# ---------- 1. Class, object, self, instance/static/class variables ----------
class Student:
    """A simple student class."""
    college = "RGM"      # static (class-level) variable
    count = 0            # static variable: total students created

    def __init__(self, name, rollno, marks):   # constructor
        self.name = name                       # instance variables
        self.rollno = rollno
        self.marks = marks
        Student.count += 1

    def talk(self):                            # instance method
        print(f"Hello I am {self.name}, roll {self.rollno}, marks {self.marks}")

    @classmethod
    def college_info(cls):                     # class method
        print("College:", cls.college, "| students created:", cls.count)

    @staticmethod
    def add(a, b):                             # static (utility) method
        return a + b


# ---------- 2. Operator overloading ----------
class Book:
    def __init__(self, title, price):
        self.title = title
        self.price = price

    def __add__(self, other):                  # magic method for +
        return self.price + other.price

    def __str__(self):                         # used by print()
        return f"Book({self.title}, {self.price})"


# ---------- 3. Method overriding + super() ----------
class Animal:
    def sound(self):
        return "some sound"


class Dog(Animal):
    def sound(self):
        return "Woof"


class Puppy(Dog):
    def sound(self):
        return "Yip + " + super().sound()


# ---------- 4. Inheritance with constructors ----------
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age


class Employee(Person):
    def __init__(self, name, age, empid):
        super().__init__(name, age)
        self.empid = empid


# ---------- 5. Multiple inheritance + MRO ----------
class A:
    def m1(self):
        return "A"


class B(A):
    pass


class C(A):
    def m1(self):
        return "C"


class D(B, C):
    pass


# ---------- 6. Encapsulation: private member + name mangling ----------
class Wallet:
    def __init__(self):
        self.__pin = 1234                      # private

    def check(self, pin):
        return pin == self.__pin


# ---------- 7. Abstract class ----------
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    def info(self):
        return "I am a vehicle"


class Bus(Vehicle):
    def start(self):
        return "Bus started"


# ---------- 8. Destructor ----------
class Temp:
    def __del__(self):
        print("destructor runs for Temp object")


if __name__ == "__main__":
    print("=== Classes and objects ===")
    s1 = Student("Karthi", 101, 67)
    s2 = Student("Sourav", 102, 98)
    s1.talk()
    s2.talk()
    Student.college_info()
    print("static add:", Student.add(10, 20))

    print("\n=== Operator overloading ===")
    b1, b2 = Book("Python", 300), Book("OOP", 450)
    print("b1 + b2 =", b1 + b2)
    print(b1)

    print("\n=== Overriding and super() ===")
    print(Puppy().sound())

    print("\n=== Inheritance with super() constructor ===")
    e = Employee("Ravi", 30, "E001")
    print(e.name, e.age, e.empid)

    print("\n=== MRO ===")
    print("D().m1() ->", D().m1())
    print("D MRO:", [cls.__name__ for cls in D.mro()])

    print("\n=== Encapsulation ===")
    w = Wallet()
    print("check 1234:", w.check(1234))
    print("name-mangled access:", w._Wallet__pin)

    print("\n=== Abstract class ===")
    try:
        Vehicle()
    except TypeError as err:
        print("Vehicle() failed:", err)
    print(Bus().start(), "|", Bus().info())

    print("\n=== Destructor ===")
    t = Temp()
    del t
    print("after del t")

    print("\n=== Reference count ===")
    t1 = Temp()
    print("getrefcount(t1) =", sys.getrefcount(t1), "(includes the temporary argument ref)")
    del t1

    print("\n=== Modules ===")
    print("square via module:", mathutils.square(4))
    print("square via from-import:", square(6))
    print("PI alias:", PI)
    print("module name in this file:", __name__)
    print("mathutils __name__:", mathutils.__name__)
