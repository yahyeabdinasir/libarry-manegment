import requests
import bs4

url = 'https://books.toscrape.com/catalogue/page-{}.html'

empty_list = []

for value in range(1, 51):
    url_pages = requests.get(url.format(value))
    soup = bs4.BeautifulSoup(url_pages.text , 'html.parser')



    # print(soup)

    books = soup.select('.product_pod')

    # iterate books

    for book in books:

        if len(book.select('.star-rating.Four'))  != 0 or len(book.select('.star-rating.Five')) !=0:
            book_title = book.select('a')[1]['title']
            empty_list.append(book_title)
            # print(empty_list)


for b in empty_list:
    print(b)








