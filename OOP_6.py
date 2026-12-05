class Rectangle:
   def __init__(self, length, breadth):
       self.length = length
       self.breadth = breadth
   def display(self):
       print("Length:", self.length)
       print("Breadth:", self.breadth)
   def calculate_area(self):
       print("Area:", self.length * self.breadth)
   def calculate_perimeter(self):
       print("Perimeter:", 2 * (self.length + self.breadth))
rectangle_1 = Rectangle(30, 15)
rectangle_2 = Rectangle(70, 35)
rectangle_1.display()
rectangle_1.calculate_area()
rectangle_1.calculate_perimeter()
rectangle_2.display()
rectangle_2.calculate_area()
rectangle_2.calculate_perimeter()
