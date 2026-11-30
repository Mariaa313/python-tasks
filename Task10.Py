# ამოცანა 1: პიცერიის შეკვეთა
SIZE_PRICES = {"small": 10, "medium": 15, "large": 20}
TOPPING_PRICE = 2
DELIVERY_PRICE = 5


def make_order(customer, size, *toppings, **extras):
    total = SIZE_PRICES[size]

    print("=" * 35)
    print(f"Customer: {customer}")
    print(f"Size: {size} - {SIZE_PRICES[size]}")

    print("Toppings:")
    for topping in toppings:
        print(f"  {topping} - {TOPPING_PRICE}")
        total += TOPPING_PRICE

    print("Extras:")
    for key, value in extras.items():
        print(f"  {key}: {value}")

    if extras.get("delivery", False):
        total += DELIVERY_PRICE
        print(f"Delivery fee - {DELIVERY_PRICE}")

    print("-" * 35)
    print(f"Total: {total}")
    print("=" * 35)
    return total


final_price = make_order("Nino", "large", "cheese", "olives", delivery=True, drink="Cola")
print("Returned price:", final_price)
print()

toppings = ["cheese", "mushrooms", "ham"]
extras = {"delivery": False, "note": "No onions"}
final_price = make_order("Luka", "medium", *toppings, **extras)
print("Returned price:", final_price)
print()


# ამოცანა 2: თამაშის ლიდერბორდი 
players = [
    {"nick": "ShadowWolf", "level": 42, "wins": 120, "losses": 30},
    {"nick": "PixelQueen", "level": 42, "wins": 95, "losses": 10},
    {"nick": "NoobMaster", "level": 7, "wins": 3, "losses": 40},
    {"nick": "DragonFly", "level": 58, "wins": 200, "losses": 100},
    {"nick": "CatLord", "level": 58, "wins": 150, "losses": 25},
]

leaderboard = sorted(players, key=lambda p: (p["level"], p["wins"]), reverse=True)
print("ლიდერბორდი:")
for p in leaderboard:
    print(f"{p['nick']} - level {p['level']}, wins {p['wins']}")
print()

stable = sorted(players, key=lambda p: p["wins"] / (p["wins"] + p["losses"]), reverse=True)
print("ყველაზე სტაბილური მოთამაშეები:")
for p in stable:
    win_rate = p["wins"] / (p["wins"] + p["losses"])
    print(f"{p['nick']} - win rate {win_rate:.2%}")
print()

nicks = [p["nick"] for p in players]
nick_top = sorted(nicks, key=lambda nick: (-len(nick), nick))
print("ნიკების ტოპი:")
for nick in nick_top:
    print(f"{nick} ({len(nick)})")
print()


# ამოცანა 3: მუსიკალური პლეილისტი 
songs = [
    {"title": "Sunrise", "artist": "Luna", "duration": 215, "plays": 5400},
    {"title": "Midnight Drive", "artist": "Neon Pulse", "duration": 187, "plays": 12800},
    {"title": "Ocean Eyes", "artist": "Luna", "duration": 243, "plays": 9100},
    {"title": "Thunder", "artist": "Neon Pulse", "duration": 201, "plays": 7600},
    {"title": "Quiet Rain", "artist": "Mira", "duration": 156, "plays": 3200},
]

def show_playlist(name, *songs):
    print(name)
    number = 1
    for song in songs:
        print(f"{number}. {song['title']} - {song['artist']} ({song['duration']} წმ)")
        number += 1

show_playlist("My Playlist", *songs)
print()

short_first = sorted(songs, key=lambda song: song["duration"])
show_playlist("Short First", *short_first)
print()

top_3 = sorted(songs, key=lambda song: song["plays"], reverse=True)[:3]
show_playlist("Top 3", *top_3)