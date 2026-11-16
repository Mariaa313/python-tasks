# 1. ლუწი რიცხვები
number = 1

while number <= 50:
    if number % 2 == 0:
        print(number)
    number += 1


# 2. ჯამი 1-დან N-მდე
n = int(input("Enter N: "))
total = 0
i = 1

while i <= n:
    total += i
    i += 1

print(f"Sum: {total}")


# 3. ფაქტორიალი
n = int(input("Enter n: "))
result = 1
i = 1

while i <= n:
    result *= i
    i += 1

print(f"{n}! = {result}")


# 4. საშუალო არითმეტიკული
count = 0
total = 0

number = int(input("Enter a number: "))

while number != 0:
    count += 1
    total += number
    number = int(input("Enter a number: "))

print(f"Count: {count}")
print(f"Sum: {total}")

if count > 0:
    print(f"Average: {total / count}")
else:
    print("No numbers entered")


# 5. გამოცნობის თამაში
secret = 7
attempts = 0
guessed = False

while attempts < 5 and not guessed:
    guess = int(input("Guess: "))
    attempts += 1

    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("You win!")
        guessed = True

if not guessed:
    print(f"You lose! The number was {secret}")