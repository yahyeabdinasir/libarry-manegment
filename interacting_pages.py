import requests
import bs4

url = 'https://books.toscrape.com/catalogue/page-{}.html'

# for rec in range(1,12):
#     print(url.format(rec))


# so also this we can go the url based on the harcoded format that we passing to the format
# print(url.format('20'))


results = requests.get(url.format("1"))
soup  = bs4.BeautifulSoup(results.text , 'html.parser' )
# there are the  classes dynamic that gives us the
# matching = soup.select('.product_pod')
# print(matching)

books = soup.select('.product_pod')
books_title = books[0].select('a')[1]['title']
print(books_title)







