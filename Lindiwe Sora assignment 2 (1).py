"Lindiwe Sora assignment 2"
"""R253610H"""

# Question 1

"Base class vehicvle"
class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_details(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")

"Sublclass car"
class Car(Vehicle):
    def __init__(self, brand, model, year, num_doors):
        super().__init__(brand, model, year)
        self.num_doors = num_doors

    def display_details(self):
        super().display_details()
        print(f"Number of Doors: {self.num_doors}")

"Subclass Bike"
class Bike(Vehicle):
    def __init__(self, brand, model, year, engine_capacity):
        super().__init__(brand, model, year)
        self.engine_capacity = engine_capacity

    def display_details(self):
        super().display_details()
        print(f"Engine Capacity: {self.engine_capacity}cc")

"Example usage"
car = Car("Mazda", "626", 2000, 4)
print("Car Details:")
car.display_details()

bike = Bike("Hyundai", "CBR500R", 2012, 400)
print("\nBike Details:")
bike.display_details()



"Question 2"




# QUESTION 3
import math

# Base class
class Shape:
    def area(self):
        raise NotImplementedError("Subclasses must implement this method")

# Circle subclass
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

# Rectangle subclass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Function to calculate total area
def total_area(shapes):
    return sum(shape.area() for shape in shapes)








#QUESTION 4

## Dog class
class Dog:
    def make_sound(self):
        print("hoof hoof!")

# Cat class
class Cat:
    def make_sound(self):
        print("Meow...")

# Function that uses duck typing
def process_sound(sound_object):
    sound_object.make_sound()

# Usage
dog = Dog()
cat = Cat()

process_sound(dog)  # Output: hoof hoof!
process_sound(cat)  # Output: Meow...


"""6"""

from abc import ABC, abstractmethod

# Abstract Base Class
class FileHandler(ABC):
    @abstractmethod
    def read(self):
        """Read data from  file"""
        pass

    @abstractmethod
    def write(self, data):
        """Write data to file"""
        pass

# Concrete class for handling text files
class TextFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, 'r') as file:
            content = file.read()
        print("Text file has been read successfully.")
        return content

    def write(self, data):
        with open(self.filename, 'w') as file:
            file.write(data)
        print("Text file has being written successfully.")

# Concrete class for handling binary files
class BinaryFileHandler(FileHandler):
    def __init__(self, filename):
        self.filename = filename

    def read(self):
        with open(self.filename, 'rb') as file:
            content = file.read()
        print("Binary file read successfully.")
        return content

    def write(self, data):
        with open(self.filename, 'wb') as file:
            file.write(data)
        print("Binary file written successfully.")

# Example usage
if __name__ == "__main__":
    # Handling a text file
    text_handler = TextFileHandler("example.txt")
    text_handler.write("Hello from a text file!")
    print(text_handler.read())

    # Handling a binary file
    binary_handler = BinaryFileHandler("example.bin")
    binary_handler.write(b'\x48\x65\x6C\x6C\x6F')  # Binary for "Hello"
    print(binary_handler.read())


