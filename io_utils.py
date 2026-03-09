import json
import logging

def load_processed_categories():
    try:
        with open('processed_categories.json', 'r', encoding='utf-8') as file:
            try:
                processed = json.load(file)
                logging.info(f'Файл {file.name} загружен')
            except json.decoder.JSONDecodeError:
                processed = []
                logging.info(
                    f'Файл {file.name}, обрабатываем с начала')  
    except FileNotFoundError:
        processed = []
        logging.info(
                    'Файл processed_categories.json не найден, '
                    'обрабатываем с начала')
    return processed

def load_books():
    try:
        with open(
            'books.json', 'r', encoding='utf-8') as file:
            try:
                all_books = json.load(file)
                logging.info(f'Файл {file.name} успешно открыт')
            except json.decoder.JSONDecodeError:
                all_books = []
                logging.warning(
                    f'Файл {file.name} пуст, обрабатываем с начала')
    except FileNotFoundError:
        all_books = []
        logging.warning(f'Файл books.json не найден')
    return all_books

def save_books(all_books, category_name):
    try:
        with open('books.json', 'w', encoding='utf-8') as file:
            json.dump(all_books, file, ensure_ascii=False, indent=4)
    except Exception as e:
        logging.error(
            f'Не удалось сохранить файл {file.name} '
            f'для категории {category_name}: {e}',
            exc_info=True)

def save_processed_categories(category_name):
    try:
        processed = load_processed_categories()
        processed.append(category_name)
        with open('processed_categories.json', 'w', encoding='utf-8') as file:
                json.dump(processed, file, ensure_ascii=False, indent=4)
    except Exception as e:
        logging.error(
            f'Не удалось сохранить файл {file.name} '
            f'для категории {category_name}: {e}',
            exc_info=True)
