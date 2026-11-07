import requests

def get_pokemon(name: str = "pikachu") -> dict:
    data = requests.get(f"https://pokeapi.co/api/v2/pokemon/{name}").json()
    return {
        "name": data["name"],
        "weight_kg": data["weight"] / 10,
        "types": [t["type"]["name"] for t in data["types"]],
    }

def get_joke() -> str:
    data = requests.get("https://v2.jokeapi.dev/joke/Programming", params={"safe-mode": True}).json()
    if data.get("type") == "twopart":
        return f'{data["setup"]} — {data["delivery"]}'
    return data.get("joke", "Шутка не нашлась")

def get_game_deal(max_price: float = 5.0) -> dict:
    deals = requests.get("https://www.cheapshark.com/api/1.0/deals", params={"upperPrice": max_price}).json()
    best = deals[0]
    return {"title": best["title"], "price": best["salePrice"], "store": best["storeID"]}

if __name__ == "__main__":
    p = get_pokemon()
    print(f"Покемон дня: {p['name']} — {p['weight_kg']} кг, типы: {', '.join(p['types'])}")
    print(f"Шутка про код: {get_joke()}")
    d = get_game_deal()
    print(f"Скидка на игру: {d['title']} — ${d['price']}")