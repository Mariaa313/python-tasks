import random
import time
from functools import wraps


# 1. ფუნქცია როგორც ობიექტი
# ამოცანა 1.1 - ფუნქციების ლექსიკონი

def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    return a / b


operations = {
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div,
}

num1 = float(input("შეიყვანეთ პირველი რიცხვი: "))
num2 = float(input("შეიყვანეთ მეორე რიცხვი: "))
op_name = input("შეიყვანეთ ოპერაცია (add, sub, mul, div): ")

func = operations.get(op_name)

if func is None:
    print("უცნობი ოპერაცია")
elif op_name == "div" and num2 == 0:
    print("ნულზე გაყოფა შეუძლებელია")
else:
    print("შედეგი:", func(num1, num2))


# 2. დეკორატორები
# ამოცანა 2.1 - მისალმება

def greet(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Starting...")
        result = func(*args, **kwargs)
        print("Done!")
        return result
    return wrapper


@greet
def say_hello(name):
    print(f"Hello, {name}!")
    return name.upper()


say_hello("Mariam")


# ამოცანა 2.2 - დროის გაზომვა

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} executed in {elapsed:.4f} seconds")
        return result
    return wrapper


@timer
def big_loop():
    total = 0
    for i in range(10_000_000):
        total += i
    return total


big_loop()


# 3. დეკორატორი პარამეტრით
# ამოცანა 3.1 - მინიმალური ასაკი

def min_age(limit):
    def decorator(func):
        @wraps(func)
        def wrapper(age, *args, **kwargs):
            if age < limit:
                print("Access denied")
                return None
            return func(age, *args, **kwargs)
        return wrapper
    return decorator


@min_age(18)
def enter_club(age):
    print("Welcome!")


enter_club(20)  # Welcome!
enter_club(15)  # Access denied


# ამოცანა 3.2 - ხელახლა ცდა

def retry(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(times):  # სულ `times` მცდელობა
                try:
                    return func(*args, **kwargs)
                except Exception:
                    pass
            print("All attempts failed")
            return None
        return wrapper
    return decorator


@retry(5)
def random_division():
    number = random.randint(0, 3)  
    print(f"Dividing 10 by {number}")
    result = 10 / number
    print(f"Result: {result}")


random_division()