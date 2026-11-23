# ამოცანა 1. დუბლიკატების მოშორება

numbers = [4, 8, 15, 8, 16, 23, 4, 42, 15, 8]

unique_numbers = list(set(numbers))
print("უნიკალური ელემენტები:", unique_numbers)
print("უნიკალური ელემენტების რაოდენობა:", len(unique_numbers))
print("23 არის უნიკალურ ელემენტებში:", 23 in set(numbers))
print()


# ამოცანა 2. სეტების ოპერაციები

ana = {'python', 'java', 'c', 'sql'}
nika = {'python', 'javascript', 'sql', 'go'}

print("ერთმა მაინც იცის:", ana | nika)
print("ორივემ იცის:", ana & nika)
print("მხოლოდ ანამ იცის:", ana - nika)

print("ერთმა მაინც იცის:", ana.union(nika))
print("ორივემ იცის:", ana.intersection(nika))
print("მხოლოდ ანამ იცის:", ana.difference(nika))
print()

# ამოცანა 3. კენჭისყრა

votes = ['Ana', 'Nika', 'Ana', 'Mari', 'Nika', 'Ana', 'Mari', 'Ana']

vote_count = {}
for name in votes:
    if name in vote_count:
        vote_count[name] += 1
    else:
        vote_count[name] = 1

for name, count in vote_count.items():
    print(f"{name}: {count}")
print()


# ამოცანა 4. მაღაზიის მარაგი

inventory = {
    'laptop': {'price': 2500, 'quantity': 5},
    'mouse': {'price': 40, 'quantity': 0},
    'keyboard': {'price': 120, 'quantity': 12},
    'monitor': {'price': 800, 'quantity': 0},
}

total_value = 0
for item in inventory.values():
    total_value += item['price'] * item['quantity']
print("მარაგის საერთო ღირებულება:", total_value)

print("ამოწურული პროდუქტები:")
for name, info in inventory.items():
    if info['quantity'] == 0:
        print(name)

product = input("შეიყვანეთ პროდუქტის სახელი: ")
amount = int(input("შეიყვანეთ რაოდენობა: "))

if product not in inventory:
    print("პროდუქტი ვერ მოიძებნა")
elif inventory[product]['quantity'] < amount:
    print("მარაგი არასაკმარისია")
else:
    inventory[product]['quantity'] -= amount
    cost = inventory[product]['price'] * amount
    print("შეძენის ღირებულება:", cost)
print()


# ამოცანა 5. Comprehension-ები

words = ['python', 'java', 'ai', 'sql', 'go', 'python']

squares = [x ** 2 for x in range(1, 11)]
print("squares", squares)

word_lengths = {word: len(word) for word in words}
print("Word lengths:", word_lengths)

first_letters = {word[0] for word in words}
print("First letters:", first_letters)