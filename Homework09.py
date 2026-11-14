import requests

genre = input("Введите жанр игры из списка(shooter, mmorpg, strategy, racing, sports): ")

url = "https://www.freetogame.com/api/games"
params = {"category": genre}

response = requests.get(url, params=params)

if response.status_code != 200:
    print("Ошибка запроса! Возможно, такого жанра не существует. Код:", response.status_code)
    exit()

games = response.json()

if not games:
    print("Игры по данному жанру не найдены.Попробуйте еще раз")
    return

print(f"\nНайдено игр в жанре '{genre}': {len(games)}. Вот первые 5:\n")

for game in games[:5]:
    title = game['title']
    platform = game['platform']
    desc = game['short_description']
    game_url = game['game_url']

    print(f"🎮 {title} ({platform})")
    print(f"Описание: {desc}")
    print(f"Ссылка: {game_url}\n")
