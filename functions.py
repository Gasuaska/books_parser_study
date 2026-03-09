import asyncio
import aiohttp
import os
import logging

from selenium.webdriver.common.by import By

from constants import RATING_MAP, URL
from io_utils import (
    load_processed_categories,
    
)

def get_categories(driver):
    categories_list = driver.find_element(By.CSS_SELECTOR, 'ul.nav')
    categories = categories_list.find_elements(By.TAG_NAME, 'a')
    categories_info = []
    for category in categories:
        category_name = category.text.strip()
        category_url = category.get_attribute('href')
        categories_info.append((category_name, category_url))
    logging.info(f'Список категорий загружен, '
                 f'найдено {len(categories_info)} категорий')
    return categories_info

def compare_processed_categories(categories_info):
    processed = load_processed_categories()
    categories_info_not_processed = []
    for name, url in categories_info:
        if name not in processed:
            categories_info_not_processed.append((name, url))
    logging.info('Список категорий обработан')
    return categories_info_not_processed


def get_books_on_page(driver):
    books = driver.find_elements(By.CSS_SELECTOR, 'article.product_pod')
    books_info = []
    for book in books:
        book_name = book.text.strip()
        book_url = book_url = book.find_element(
            By.TAG_NAME, 'h3').find_element(
                By.TAG_NAME, 'a').get_attribute('href')
        books_info.append((book_name, book_url))
    return books_info

def get_book_rating(book):
    book_name_div = book.find_elements(By.CSS_SELECTOR, 'div.product_main')[0]
    book_name = book_name_div.find_elements(By.TAG_NAME, 'h1')[0].text
    try:
        rating = book.find_element(By.CSS_SELECTOR, 'p.star-rating')
        rating_word = rating.get_attribute('class').split(' ')[1]
        if rating_word in RATING_MAP.keys():
            rating = RATING_MAP[rating_word]
        return rating
    except:
        logging.warning(
            f'Рейтинг для книги {book_name} не найден или неизвестен')
        return 0

def get_cover_url(book):
    book = book.find_elements(By.CSS_SELECTOR, 'div.carousel-inner')[0]
    img = book.find_elements(By.TAG_NAME, 'img')[0]
    cover_url = img.get_attribute('src')
    return cover_url


def parse_books_on_page(category, driver):
    books_on_page = []
    book_data = {}
    books_info = get_books_on_page(driver)
    page_url = driver.current_url

    for book_name, book_url in books_info:
        driver.get(book_url)
        book = driver.find_element(By.CSS_SELECTOR, 'article.product_page')
        title_div = book.find_element(
            By.CSS_SELECTOR, 'div.product_main')
        title = title_div.find_element(By.TAG_NAME, 'h1').text.strip()
        price = book.find_element(
            By.CSS_SELECTOR, 'p.price_color').text.strip()
        availability = book.find_element(
            By.CSS_SELECTOR, 'p.availability').text.strip()
        rating = get_book_rating(book)
        try:
            description_div = book.find_element(By.ID, 'product_description')
            description = description_div.find_element(
                By.XPATH, 'following-sibling::p').text.strip()
        except:
            description = ''
        cover_url = get_cover_url(book)
        table = driver.find_element(By.CSS_SELECTOR, 'table.table-striped')
        rows = table.find_elements(By.TAG_NAME, 'tr')
        upc = None
        for row in rows:
            header = row.find_element(By.TAG_NAME, 'th').text.strip()
            value = row.find_element(By.TAG_NAME, 'td').text.strip()
            if header == "UPC":
                upc = value
                break

        book_data = {
            'upc': upc,
            'title': title,
            'price': price,
            'availability': availability,
            'category': category,
            'rating': rating,
            'description': description,
            'cover_url': cover_url,
        }
        books_on_page.append(book_data)
        driver.get(page_url)
    return books_on_page

async def download_cover(session, cover, folder='covers'):
    os.makedirs(folder, exist_ok=True)
    filename = f'{cover[0]}.jpg'
    path = os.path.join(folder, filename)
    url = cover[1]
    async with session.get(url) as response:
        if response.status == 200:
            content = await response.read()
            with open(path, 'wb') as file:
                file.write(content)
        else:
            logging.error(f'Ошибка: {url} статус {response.status}')

async def download_all_covers(all_covers):
    async with aiohttp.ClientSession() as session:
        tasks = [download_cover(session, cover) for cover in all_covers.items()]
        await asyncio.gather(*tasks)
    logging.info(f'Загружено {len(all_covers)} обложек')