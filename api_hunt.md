# API-охота (Урок 8)

## 1. PokeAPI — покемоны
- **Адрес:** `https://pokeapi.co/api/v2/pokemon/pikachu`
- **Метод:** GET
- **Параметры:** нет (имя передаётся в пути URL)
- **Что полезного в ответе:** `weight` (вес в гектограммах), `types` (типы покемонов), `abilities`, `stats`. Пример: Пикачу весит 60 (6.0 кг), тип — `electric`.
- **Вызванная ошибка:** `https://pokeapi.co/api/v2/pokemon/kotopes` → **404 Not Found** (сервер объясняет: `Not Found`).

## 2. Open-Meteo — погода (с параметрами)
- **Адрес:** `https://api.open-meteo.com/v1/forecast`
- **Метод:** GET
- **Параметры:** `latitude=56.48`, `longitude=84.95`, `current=temperature_2m,wind_speed_10m`
- **Что полезного в ответе:** текущая температура (`temperature_2m`) и скорость ветра (`wind_speed_10m`) в Томске.
- **Вызванная ошибка:** `latitude=999` → **400 Bad Request** (сервер объясняет: `Latitude must be in range of -90 to 90°`).

## 3. JokeAPI — шутки про код
- **Адрес:** `https://v2.jokeapi.dev/joke/Programming`
- **Метод:** GET
- **Параметры:** `safe-mode` (безопасный контент)
- **Что полезного в ответе:** случайная шутка про программирование (`joke` — для одиночной, или `setup` + `delivery` — для двусоставной).
- **Вызванная ошибка:** запрос с несуществующей категорией `https://v2.jokeapi.dev/joke/NotACategory` → **404** (в теле есть `error: true` и `message`).