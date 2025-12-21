import bs4
import requests


#_________requesting the url __________#
# results  = requests.get('https://www.videoschool.com/')
#
# #___________parising the content the brings back the reqquest of the url
# sopup = bs4.BeautifulSoup(results.text, 'html.parser' )
# #________selcting the specifiv like the title of the website
# print(sopup.select("p")[6].getText())
# #

#

# print(sopup.select('div'))


#________extracting the classes using the . that returns all elements that using that classes
# central_block=bs4.BeautifulSoup(results.text, 'html.parser' )
# passing_h =  central_block.select(".fusion-text.fusion-text-1 h5 ")
# print(central_block.select(".fusion-text.fusion-text-1 h5 ")) # means all the values from the h5 that has the class that we have passed so far
#______looping throught  the text  of h5
# for all_txt in passing_h :
#     print(all_txt.getText())
# print(sopup.select('div'))




#___________donwloadin the image into my pc from the web ____
# results  = requests.get('https://visit-puntland.com/destinations')
# sopup = bs4.BeautifulSoup(results.text , 'html.parser')
# images = sopup.select('img')
# print(images)
# print(results.text[:1000])
