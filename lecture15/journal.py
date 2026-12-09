# ამოცანა 1 - ჩანაწერების ჟურნალი

while True:
    entry = input("შეიყვანეთ ჩანაწერი (გასასვლელად - exit): ")
    if entry == "exit":
        break
    with open("journal.txt", "a", encoding="utf-8") as file:
        file.write(entry + "\n")