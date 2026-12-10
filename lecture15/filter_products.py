import csv

# ამოცანა 2 - პროდუქტების გაფილტვრა ფასის მიხედვით

while True:
    user_input = input("შეიყვანეთ მინიმალური ფასი: ")
    try:
        min_price = float(user_input)
        break
    except ValueError:
        print("გთხოვთ, შეიყვანოთ რიცხვი.")

with open("products.csv", "r", encoding="utf-8", newline="") as infile:
    reader = csv.DictReader(infile)
    fieldnames = reader.fieldnames or []
    filtered = [row for row in reader if float(row["price"]) > min_price]

with open("filtered_products.csv", "w", encoding="utf-8", newline="") as outfile:
    writer = csv.DictWriter(outfile, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(filtered)

print(f"შენახულია {len(filtered)} პროდუქტი filtered_products.csv-ში.")