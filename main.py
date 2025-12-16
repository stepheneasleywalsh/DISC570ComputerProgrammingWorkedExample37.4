import requests
from bs4 import BeautifulSoup

def getPrices(name):
    page = requests.get("https://www.books.ie/catalogsearch/result/?q="+name)
    soup = BeautifulSoup(page.content,"html.parser")
    prices = []
    for s in soup.find_all("span", class_="price"):
        prices.append(float(s.text.replace("€","")))
    prices.sort()
    return(prices[0])

book = input("What is the name of your book?")
print("The cheapest price is: ")
print(getPrices(book))