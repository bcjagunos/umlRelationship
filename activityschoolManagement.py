#-EXER 1-
class Person:
    def __init__(self, name : str, age : int):
        self.name = name
        self. age = age

person1 = Person("Lina", 20)

print(f"Name: {person1.name}")
print(f"Age: {person1.age}")
print()


#--EXER 2--
class Person2:
    def __init__(self, name : str, age : int):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age

person1 = Person2("Lina", 20)

print(f"Name: {person1.name}")
print(f"Age: {person1.get_age()}")
print()

#REFLECTION
# It is better to use get_age since it is faster and easier.

#---EXER 3---
class Person3:
    def __init__(self, name : str, age : int):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age

class Student(Person3):
    def study(self):
        print(f"{self.name} is studying")

student = Student("Lina", 20)

print(f"Name: {person1.name}")
print(f"Age: {person1.get_age()}")
student.study()
print()


#---EXER 4---
class Person4:
    def __init__(self, name : str, age : int):
        self.name = name
        self._age = age

    def get_age(self):
        return self._age

class Teacher(Person4):
    def teach(self):
        print(f"{self.name} is teaching")

teacher = Teacher("Mona", 20)

print(f"Name: {teacher.name}")
print(f"Age: {teacher.get_age()}")
teacher.teach()
print()


#---EXER 5---
class Person5:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Student(Person5):
    def activity(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person5):
    def activity(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


def show_person_details(person: Person5):
    person.display_info()
    person.activity()
    person.role()

if __name__ == "__main__":
    lina = Student("Lina", 20)
    mona = Teacher("Mona", 30)

    show_person_details(lina)
    print("-" * 20)
    show_person_details(mona)

#---EXER 6---
from abc import ABC, abstractmethod


class Person6(ABC):
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    @abstractmethod
    def role(self):
        pass


class Student(Person6):
    def activity(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person6):
    def activity(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


#---EXER 7---
from abc import ABC, abstractmethod


class Person7(ABC):
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    @abstractmethod
    def role(self):
        pass


class Student(Person7):
    def activity(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person7):
    def activity(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


class Principal(Person7):
    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")


def show_person_details(person):
    person.display_info()
    if isinstance(person, (Student, Teacher)):
        person.activity()
    elif isinstance(person, Principal):
        person.manage_school()
    person.role()


if __name__ == "__main__":
    lina = Student("Lina", 20)
    mona = Teacher("Mona", 30)
    mr_x = Principal("Mr. X", 55)

    for person in (lina, mona, mr_x):
        show_person_details(person)
        print("-" * 20)

#---EXER 8---
from abc import ABC, abstractmethod


class Person8(ABC):
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    @abstractmethod
    def role(self):
        pass


class Student(Person8):
    def activity(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person8):
    def activity(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


class Principal(Person8):
    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")


class GuidanceCounselor(Person8):
    def assist_students(self):
        print(f"{self.name} is assisting students")

    def role(self):
        print(f"{self.name} is a guidance counselor")


def show_person_details(person):
    person.display_info()
    if isinstance(person, (Student, Teacher)):
        person.activity()
    elif isinstance(person, Principal):
        person.manage_school()
    elif isinstance(person, GuidanceCounselor):
        person.assist_students()
    person.role()


if __name__ == "__main__":
    lina = Student("Lina", 20)
    mona = Teacher("Mona", 30)
    mr_x = Principal("Mr. X", 55)
    counselor = GuidanceCounselor("Ms. Cruz", 38)

    for person in (lina, mona, mr_x, counselor):
        show_person_details(person)
        print("-" * 20)

#---EXER 9---
from abc import ABC, abstractmethod


class Person9(ABC):
    def __init__(self, name: str, age: int):
        # Encapsulation: private/protected-style attributes accessed via properties/methods
        self._name = name
        self._age = age

    @property
    def name(self) -> str:
        return self._name

    @property
    def age(self) -> int:
        return self._age

    @age.setter
    def age(self, value: int):
        if value < 0:
            raise ValueError("Age cannot be negative.")
        self._age = value

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    @abstractmethod
    def role(self):
        pass


class Student(Person9):
    def activity(self):
        print(f"{self.name} is studying")

    def role(self):
        print(f"{self.name} is a student")


class Teacher(Person9):
    def activity(self):
        print(f"{self.name} is teaching")

    def role(self):
        print(f"{self.name} is a teacher")


class Principal(Person9):
    def manage_school(self):
        print(f"{self.name} is managing the school")

    def role(self):
        print(f"{self.name} is the principal")


class GuidanceCounselor(Person9):
    def assist_students(self):
        print(f"{self.name} is assisting students")

    def role(self):
        print(f"{self.name} is a guidance counselor")


if __name__ == "__main__":
    lina = Student("Lina", 20)
    mona = Teacher("Mona", 30)
    mr_x = Principal("Mr. X", 55)
    counselor = GuidanceCounselor("Ms. Cruz", 38)

    people = [lina, mona, mr_x, counselor]

    for person in people:
        person.display_info()
        person.role()
        print("-" * 25)

#---REFLECTION---
#1. How does encapsulation protect information in the Person class?
#   Encapsulation bundles a person's data (name and age) with the methods that access or modify it, while hiding internal attributes (_name and _age) behind properties and validation rules (such as preventing a negative age). Instead of letting outside code freely corrupt object state, updates go through controlled interfaces.

#2. How does Student inherit features from Person?
#   By defining class Student(Person):, Student automatically receives Person's __init__ setup, properties (name, age), and shared methods like display_info() without rewriting them. It can also add its own methods (like activity()) and provide its own version of role().

#3. Why can role() produce different results for different objects?
#   Because of polymorphism, each subclass (Student, Teacher, Principal, GuidanceCounselor) overrides role() with its own behavior. When you loop through a list of objects and call person.role(), Python dynamically resolves the method on each object's actual class at runtime.   

#4. Why is Person made an abstract class?
#   Making Person inherit from ABC with @abstractmethod def role(self): serves two purposes:It prevents creating a generic Person object directly when a concrete role is expected.It enforces a contract so every subclass must implement role() before it can be instantiated.

# 5. How do the four pillars work together in this program?
#   Abstraction defines the high-level Person blueprint and requires role() without exposing how each role works.   Encapsulation keeps each person's internal attributes (_name, _age) protected and controlled through accessors/validation.Inheritance lets Student, Teacher, Principal, and GuidanceCounselor reuse common Person attributes and display_info() while specializing their behaviors.   Polymorphism lets you store different school roles in one people list and call person.role() uniformly while getting role-specific output for each one.   