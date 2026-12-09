import sys


# ამოცანა 1 - ლუწი რიცხვები

def evens(n):
    for i in range(0, n + 1, 2):
        yield i


for num in evens(10):
    print(num)


# ამოცანა 2 - კენტი რიცხვების კვადრატები

print(sum(x * x for x in range(1, 11) if x % 2 == 1))  # 165


# ამოცანა 3 - გაერთიანება yield from-ით

def my_chain(*iterables):
    for iterable in iterables:
        yield from iterable


print(list(my_chain([1, 2], (3, 4), "ab")))
# [1, 2, 3, 4, 'a', 'b']


# ამოცანა 4 - მეხსიერების შედარება

squares_list = [x * x for x in range(1, 100_001)]
squares_gen = (x * x for x in range(1, 100_001))

print("სია:", sys.getsizeof(squares_list), "ბაიტი")
print("გენერატორი:", sys.getsizeof(squares_gen), "ბაიტი")

# განსხვავების მიზეზი:
# სია ყველა 100 000 რიცხვს ერთად ინახავს მეხსიერებაში, ამიტომ მეტ ადგილს იკავებს.
# გენერატორი კი რიცხვებს სათითაოდ ქმნის და წინასწარ არ ინახავს, ამიტომ ნაკლებ მეხსიერებას იყენებს
# sys.getsizeof სიის შემთხვევაში მხოლოდ სიის ზომას ითვლის და არა მასში არსებული რიცხვების ზომას, ამიტომ რეალურად სია უფრო მეტ მეხსიერებას იკავებს