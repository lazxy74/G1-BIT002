# data_scraper.py
import requests
from lxml import etree
import pandas as pd
from book_categories import GENRES
import chardet



def get_total_pages(url):
    """
    獲取該網頁上圖書總數，返回所有該類圖書占用的網頁數
    """
    response = requests.get(url)
    encoding = chardet.detect(response.content)['encoding']
    response.encoding = encoding
    tree = etree.HTML(response.content)

    page_down = tree.xpath('//*[@id="default"]/div/div/div/div/section/div[2]/div/ul/li[1]/text()')

    if page_down:
        page_nums = page_down[0].strip()
        x = page_nums.split('of')
        if len(x) == 2:
            total_pages = int(x[1])
            return total_pages
    else:
        return 1


def map_start_to_score(star_rating):
    """
    將星評等級轉換爲數字等級并返回，其中1表示一個星，2表示二個星，...，5表示五個星
    """
    star_score = 0
    if star_rating == 'One':
        return 1
    elif star_rating == 'Two':
        return  2
    elif star_rating == 'Three':
        return  3
    elif star_rating == 'Four':
        return 4
    elif star_rating == 'Five':
        return  5
    return star_score


class BookScraper(object):

    def __init__(self):
        self.base_url = "https://books.toscrape.com/catalogue/category/books/"
        self.data = []

    def scrape_data(self, genre, genre_list):
        number = genre_list.index(genre) + 2
        url = self.base_url + f"{genre.lower().replace(' ', '-')}_{number}/index.html" # 構建完整的url
        total_pages = get_total_pages(url)  # 定義函數，獲取頁面總數

        for page in range(1, total_pages+1):
            if total_pages == 1:
                single_url = url
            else:
                single_url = f"https://books.toscrape.com/catalogue/category/books/{genre.lower().replace(' ', '-')}_{number}/page-{page}.html"   # 遍歷每個頁面的url
            response = requests.get(url=single_url) # 獲取網頁的數據
            encoding = chardet.detect(response.content)['encoding']
            response.encoding = encoding
            html = etree.HTML(response.text)       # 構建HTML文檔數據
            books = html.xpath('//*[@id="default"]/div/div/div/div/section/div[2]/ol/li')   # 獲取關於書籍的數據
            for book in books:
                """
                基礎内容：獲取圖書名稱title, 價格price, 評分（數字形式）start_score
                """
                title = book.xpath('./article/h3/a/@title')[0]
                price = book.xpath('./article/div[2]/p[1]/text()')[0][1:]
                price = float(price)
                start_score = map_start_to_score(book.xpath('./article/p/@class')[0].split()[-1])
                link = book.xpath('./article/h3/a/@href')[0]
                """
                進階内容：爬取圖書的介紹文本
                注意：存在沒有介紹文本的數據，需用一個空字符串代替。用異常處理。
                """

                article_url = self.base_url.replace('category/books/', link.strip('../'))
                article_response = requests.get(article_url)
                encoding = chardet.detect(article_response.content)['encoding']
                article_response.encoding = encoding
                article_html = etree.HTML(article_response.text)
                try:
                    description = article_html.xpath('//*[@id="content_inner"]/article/p/text()')[0]
                except:
                    description = ''

                self.data.append({'Title': title, 'Price': price, 'Rating': start_score, 'Description': description})

    def save_to_csv(self, genre, filename='books_data.csv'):
        df = pd.DataFrame(self.data)
        df.to_csv(f'books/{genre}_{filename}', index=False, encoding='utf-8-sig')


# """
# 可用下面的程序測試你的程序，運行整體程序時要注釋掉
# """
# if __name__ == '__main__':
#     genre = 'Science Fiction'  # Mystery類型圖書
#     scraper = BookScraper()
#     scraper.scrape_data(genre, GENRES)
#     scraper.save_to_csv(genre)
