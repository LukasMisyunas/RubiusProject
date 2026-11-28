import requests
from bs4 import BeautifulSoup
import json
import os

BASE_URL = 'https://books.toscrape.com/'
PAGE_URL = f'{BASE_URL}catalogue/page-1.html'

def get_books():
    books_list = []
    
    try:
        # Отправляем запрос на сайт
        print("Загружаем страницу...")
        response = requests.get(PAGE_URL, timeout=10)
        response.raise_for_status() # Проверяем, что сайт ответил (нет ошибки 404 и т.д.)
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при подключении к сайту: {e}")
        return books_list # Возвращаем пустой список, чтобы программа не упала

    soup = BeautifulSoup(response.content, "html.parser")
    
    cards = soup.select("article.product_pod")
    
    if not cards:
        print("Не удалось найти книги на странице. Возможно, изменилась верстка.")
        return books_list

    for card in cards:
        try:
            # Название книги (в теге h3 -> a, берем атрибут title)
            title = card.select_one("h3 a")["title"]
            price_text = card.select_one("p.price_color").get_text(strip=True)
            availability_text = card.select_one("p.instock.availability").get_text(strip=True)
            in_stock = "In stock" in availability_text
            
            # Создаем словарь для книги
            book = {
                "title": title,
                "price": price_text,
                "in_stock": in_stock
            }
            books_list.append(book)
            
        except Exception as e:
            # Если вдруг у одной книги не нашлось какого-то поля, пропускаем её, 
            # но программа продолжает работать
            print(f"Пропущена книга из-за ошибки парсинга: {e}")
            continue

    return books_list

def filter_by_price(books, max_price):
    """Фильтруем книги по максимальной цене"""
    filtered = []
    
    for book in books:
        clean_price_str = book["price"].replace("£", "").strip()
        try:
            price_num = float(clean_price_str)
        except ValueError:
            continue # Если не удалось превратить в число, пропускаем
            
        # Если цена меньше или равна введенной, добавляем в список
        if price_num <= max_price:
            filtered.append(book)
            
    # Сортируем по возрастанию цены (от дешевых к дорогим)
    filtered.sort(key=lambda x: float(x["price"].replace("£", "").strip()))
    
    return filtered

def save_to_json(books, filename="books.json"):
    """Сохраняет данные в JSON файл"""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            # ensure_ascii=False нужен, чтобы русские символы и спецзнаки не превращались в кракозябры
            json.dump(books, f, ensure_ascii=False, indent=4)
        print(f"Данные успешно сохранены в файл {filename}")
    except Exception as e:
        print(f"Ошибка при сохранении в файл: {e}")

# --- Основная программа
if __name__ == "__main__":
    print("--- Парсер книжного магазина ---")
    
    # Шаг 1: Получаем все книги
    all_books = get_books()
    print(f"Всего собрано книг: {len(all_books)}")
    
    if all_books:
        # Сохраняем все собранные книги в файл (по желанию можно сохранить только отфильтрованные)
        save_to_json(all_books, "all_books.json")
        
        # Шаг 2: Просим пользователя ввести цену
        try:
            user_input = input("\nВведите максимальную цену (в фунтах, например 20): ")
            max_price = float(user_input.replace(",", ".")) # На случай если введут с запятой
        except ValueError:
            print("Вы ввели не число. Показываем все книги.")
            max_price = float('inf') # Устанавливаем бесконечность, чтобы прошли все книги
            
        # Шаг 3: Фильтруем
        cheap_books = filter_by_price(all_books, max_price)
        
        print(f"\nНайдено книг дешевле {max_price}: {len(cheap_books)}")
        
        # Шаг 4: Выводим результат
        if cheap_books:
            # Бонус: выводим только 5 самых дешевых
            print("\nТоп-5 самых дешевых книг:")
            for i, book in enumerate(cheap_books[:5], start=1):
                status = "В наличии" if book["in_stock"] else "Нет в наличии"
                print(f"{i}. {book['title']} | {book['price']} | {status}")
                
            # Сохраняем отфильтрованные результаты в другой файл
            save_to_json(cheap_books, "cheap_books.json")
        else:
            print("К сожалению, книг с такой ценой не нашлось.")
    else:
        print("Не удалось собрать данные. Проверьте подключение к интернету.")
