# О программе

Это - учебный парсер для сбора информации о книгах с сайта 
[Books to Scrape](http://books.toscrape.com):

1) программа сравнивает, какие категории уже были обработаны (находятся в 
processed_categories.json), и начинает с необработанных.

2) браузер автоматически проходит по всем книгам категории, сохраняя данные в 
books.json.

3) Обложки асинхронно скачиваются в папку covers.

4) Все логируется в parser_log.log.

# Технологии

Основная технология - управление браузером с помощью **Selenium** и асинхронное 
 скачивание с использованием библиотеки **asyncio**. Полный список технологий 
 можно узнать в файле *requirements.txt*.

# 📁 Какие файлы используются

1) processed_categories.json

Содержит:

- список обработанных категорий

Пример:

```json
[
    "Travel",
    "Mystery",
    "Historical Fiction",
    "Sequential Art",
    "Classics",
    "Philosophy",
    "Romance"
]
```


2) books.json

Содержит:

- UPC книги

- Название книги

- Цену книги

- Доступность для заказа

- Категорию

- Рейтинг книги

- Описание книги

- Ссылку на обложку

Пример:

```json
[
    {
        "upc": "a22124811bfa8350",
        "title": "It's Only the Himalayas",
        "price": "£45.17",
        "availability": "In stock (19 available)",
        "category": "Travel",
        "rating": 2,
        "description": "£45.17",
        "cover_url": "https://books.toscrape.com/media/cache/6d/41/6d418a73cc7d4ecfd75ca11d854041db.jpg"
    },
    {
        "upc": "ce60436f52c5ee68",
        "title": "Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond",
        "price": "£49.43",
        "availability": "In stock (15 available)",
        "category": "Travel",
        "rating": 4,
        "description": "£49.43",
        "cover_url": "https://books.toscrape.com/media/cache/fe/8a/fe8af6ceec7718986380c0fde9b3b34f.jpg"
    }
]
```


3) parser_log.log

Логи работы программы.


# ▶️ Как пользоваться (по шагам)

Вся работа происходит в терминале!

Настройка программы:

## Шаг 1. Склонируйте проект с гитхаба:

```bash
git clone https://github.com/Gasuaska/books_parser_study.git
```

## Шаг 2. Настройте виртуальное окружение и установите зависимости:

Настройка виртуального окружения: 


Команда для Windows:

```bash
python -m venv venv
```

Команда для Linux и macOS:

```bash
python3 -m venv venv 
```

Команда для Windows:

```bash
source venv/Scripts/activate
```

Для Linux и macOS:

```bash
source venv/bin/activate 
```

Установка зависимостей:


```bash
pip install -r requirements.txt
```

## Шаг 3. Запуск программы:

Команда для Windows:

```bash
python main.py
```

Для Linux и macOS:

```bash
python3 main.py
```

## Шаг 4. Просмотр логов

Все логи содержатся в **parser_log.log**.


Чтобы остановить программу, нажмите Ctrl+C в терминале
