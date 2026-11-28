import requests
from bs4 import BeautifulSoup
import json
import os
import msvcrt

url = 'https://books.toscrape.com/'
money_url = 'https://v6.exchangerate-api.com/v6/ef38a0c84ed22f179b58fbe7/latest/GBP'
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

books = []
cards = soup.find_all("article", class_="product_pod")

# функция перевода валют
def change_cur(price, currency):
    response = requests.get(money_url)
    data = response.json()
    
    rate = data["conversion_rates"][currency]
    result = round(price * rate, 2)
    
    return result

# перебираем каждую карточку
for card in cards:
    # Находим название
    h3_tag = card.find("h3")
    a_tag = h3_tag.find("a")
    title = a_tag["title"]

    price_tag = card.find("p", class_="price_color")
    price_text = price_tag.text.replace("£", "")
    price_gbp = float(price_text)
    price = change_cur(price_gbp, "RUB")
    
    stock_tag = card.find("p", class_="instock availability")
    if "In stock" in stock_tag.text:
        in_stock = True
    else:
        in_stock = False
        
    #складываем данные
    book = {
        "title": title,
        "price": price,
        "in_stock": in_stock
    }
    books.append(book)

print("Всего собрано книг:", len(books))

file_all = open("all_books.json", "w", encoding="utf-8")
json.dump(books, file_all, ensure_ascii=False, indent=4)
file_all.close()

while True:
    max_price = float(input("\nВведите максимальную цену в рублях (например, 2000): "))

    # отбираем книги по цене
    cheap_books = []
    for book in books:
        if book["price"] <= max_price:
            cheap_books.append(book)

    n = len(cheap_books)
    for i in range(n):
        for j in range(0, n - i - 1):
            if cheap_books[j]["price"] > cheap_books[j + 1]["price"]:
                # Меняем книги местами
                temp = cheap_books[j]
                cheap_books[j] = cheap_books[j + 1]
                cheap_books[j + 1] = temp

    if len(cheap_books) > 0:
        # Сохраняем все подходящие книги в файл
        file_cheap = open("cheap_books.json", "w", encoding="utf-8")
        json.dump(cheap_books, file_cheap, ensure_ascii=False, indent=4)
        file_cheap.close()

        start = 0
        step = 5

        #ПИСАЛА ИИШКА НИЖЕ
        while True:
            os.system('cls')

            end = start + step
            page_books = cheap_books[start:end]
            number = start + 1

            print(f"Показаны книги с {start + 1} по {start + len(page_books)} из {len(cheap_books)}:\n")

            for book in page_books:
                if book["in_stock"] == True:
                    stat = "В наличии"
                else:
                    stat = "Нет в наличии"

                print(number, ".", book["title"], "|", book["price"], "RUB |", stat)
                number = number + 1

            print("\n[→] - дальше | [←] - назад | [q] - новая цена | [e] - выйти")
            
            key = msvcrt.getch()

            if key == b'\xe0' or key == b'\x00':
                arrow = msvcrt.getch()
                
                if arrow == b'M':
                    if end < len(cheap_books):
                        start = start + step
                elif arrow == b'K':
                    if start - step >= 0:
                        start = start - step
            elif key == b'q' or key == b'\xa9': # q или й
                break
            elif key == b'e' or key == b'\xe3': # e или у
                exit()
    # КОНЕЦ ИИШКИ
    else:
        print("Книг дешевле этой цены нет.")
        a = input('Хотите выбрать другую цену нажмите "y"; Не хотите "n": ')
        if a != "y":
            break
