# ამოცანა 1 - წიგნი

class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        print(f'{self.title} - {self.author} ({self.pages} გვერდი)')


book_1 = Book('ვეფხისტყაოსანი', 'შოთა რუსთაველი', 320)
book_2 = Book('დიდოსტატის მარჯვენა', 'კონსტანტინე გამსახურდია', 350)
book_1.info()
book_2.info()


# ამოცანა 2 - მართკუთხედი

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


rectangle = Rectangle(4, 6)
print(rectangle.area())
print(rectangle.perimeter())
print(rectangle.is_square())


# ამოცანა 3 - სტუდენტი

class Student:
    university = 'აგრარული უნივერსიტეტი'

    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print('ქულა უნდა იყოს 0-დან 100-ის ჩათვლით')

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


student_1 = Student('გიორგი')
student_2 = Student('მარიამი')
student_1.add_grade(90)
student_1.add_grade(80)
student_1.add_grade(100)
student_1.add_grade(150)
print(student_1.average())
print(student_2.average())
print(student_1.grades)
print(student_2.grades)


# ამოცანა 4 - საბანკო ანგარიში

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print('თანხა უნდა იყოს დადებითი')
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print('თანხა უნდა იყოს დადებითი')
            return
        if amount > self.balance:
            print('არასაკმარისი თანხა')
            return
        self.balance -= amount

    def show_balance(self):
        print(f'{self.owner}: {self.balance} ლარი')


account = BankAccount('ნინო', 100)
account.deposit(50)
account.withdraw(500)
account.withdraw(70)
account.show_balance()