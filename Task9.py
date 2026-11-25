# ამოცანა 1
def print_ticket(passenger, destination, ticket_class):
    print('--- TICKET ---')
    print('Passenger:', passenger)
    print('Destination:', destination)
    print('Class:', ticket_class)

print_ticket('Nika', 'Batumi', 'Economy')
print_ticket(passenger='Mari', destination='Kutaisi', ticket_class='Business')
print_ticket('Luka', 'Batumi', ticket_class='Economy')

# ამოცანა 2
def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32

f0 = celsius_to_fahrenheit(0)
f37 = celsius_to_fahrenheit(37)
f100 = celsius_to_fahrenheit(100)

print(f'0C = {f0}F')
print(f'37C = {f37}F')
print(f'100C = {f100}F')

def is_warm(celsius, limit=20):
    return celsius > limit

print(is_warm(25))
print(is_warm(25, 30))
print(is_warm(limit=10, celsius=15))

# ამოცანა 3
def analyze_numbers(numbers):
    smallest = min(numbers)
    largest = max(numbers)
    average = sum(numbers) / len(numbers)
    return smallest, largest, average

low, high, avg = analyze_numbers([12, 7, 25, 3, 18])
print(f'Min: {low}, Max: {high}, Average: {avg}')

result = analyze_numbers([12, 7, 25, 3, 18])
print(result)


# ამოცანა 4
def add_student(name, group=None):
    if group is None:
        group = []
    if name not in group:
        group.append(name)
    return group

group_a = add_student('Ana')
print(group_a)
group_b = add_student('Nika')
print(group_b)
group_a = add_student('Mari', group_a)
print(group_a)
group_a = add_student('Ana', group_a)
print(group_a)

print('group_a:', group_a)
print('group_b:', group_b)


# ამოცანა 5
def check_password(password):
    if len(password) <= 6:
        return 'Too short'

    if password.isdigit():
        return 'Weak'

    has_digit = False
    has_letter = False
    for ch in password:
        if ch.isdigit():
            has_digit = True
        if ch.isalpha():
            has_letter = True

    if not has_digit or not has_letter:
        return 'Medium'

    return 'Strong'

passwords = ['abc', '1234567', 'qwerty', 'python3', 'Tbilisi2024']

for password in passwords:
    print(f'{password} -> {check_password(password)}')