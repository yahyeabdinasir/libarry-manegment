
import bs4
import requests

results  = requests.get('https://www.freepik.com/images')
soup = bs4.BeautifulSoup(results.text , 'html.parser')
images = soup.select('._1286nb1433')[0]['src']


# for img_item in images:
#     print(img_item)

image1 = requests.get(images)

print(image1.content)

#-----------so this will just download the file with the below name
f = open('my_images.jpg' , 'wb')
f.write(image1.content)
f.close()