import logging
import re
import asyncio

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from functions import (get_categories,
                       compare_processed_categories,
                       parse_books_on_page,
                       download_all_covers,
                       )
from io_utils import (save_processed_categories,
                      load_books,
                      save_books,
                      )
from constants import URL

if __name__ == '__main__':
    logging.basicConfig(
        level=logging.INFO,
        encoding='utf-8',
        filename='parser_log.log',
        filemode='w')
    
    options = webdriver.ChromeOptions()

    driver = webdriver.Chrome(options=options)
    logging.info('Парсер запущен')
    driver.get(URL)
    logging.info(f'Страница {URL} загружена')
    categories_info = get_categories(driver)
    categories_info = compare_processed_categories(categories_info)

    try:
        for category_name, category_url in categories_info[1:]:
            driver.get(category_url)
            i = 0
            logging.info(f'Страница {category_url} загружена')

            all_books = load_books()
            logging.info(f'Загружено {len(all_books)} обработанных книг')

            while True:
                current_page_url = driver.current_url
                i += 1
                logging.info(
                    f'Обработана страница {i} категории {category_name}')
                all_books.extend(
                    parse_books_on_page(category_name, driver))
                save_books(all_books,category_name)
                link = driver.find_elements(By.CSS_SELECTOR, 'li.next')
                if not link:
                    logging.info('Последняя страница категории')
                    break
                link = driver.find_elements(By.CSS_SELECTOR, 'li.next a')
                if not link:
                    logging.info('Последняя страница категории')
                    break
                next_page = link[0].get_attribute('href')
                driver.get(next_page)
            save_processed_categories(category_name)
            logging.info(f'Категория {category_name} обработана')
    except KeyboardInterrupt:
        logging.warning('Парсер остановлен пользователем')
    finally:
        driver.quit()
        logging.info('Парсер успешно завершил работу')
        
    all_books = load_books()
    all_covers = {}
    for book in all_books:
        safe_name = re.sub(
            r'[\\/:"*?<>|]+', '_', f'{book['title']}_{book['upc']}')
        all_covers[safe_name] = book['cover_url']
        
    asyncio.run(download_all_covers(all_covers))
