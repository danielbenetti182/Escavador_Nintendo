import requests
from bs4 import BeautifulSoup


#prototipação
def extract_data(link):
    resposta = requests.get(link)
    resposta.encoding = "utf-8"
    soup = BeautifulSoup(resposta.text, 'html.parser') # transformando o texto em sopa
    title = soup.find("h1").text.strip() # find() é usado para encontrar o primeiro elemento que corresponde ao seletor CSS fornecido
    price_text = soup.find("p", class_="price_color").text.strip()
    price_convert = price_text.replace("£", "") #.replace(".", "").replace(",", ".") comentado esta parte apenas por que o site é com preços europeus
    price = float(price_convert)
    print(f"Produto: {title} | Valor: {price:.2f}")


lista_link = [
    'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html', 
    'https://books.toscrape.com/catalogue/tipping-the-velvet_999/index.html',
    'https://books.toscrape.com/catalogue/the-coming-woman-a-novel-based-on-the-life-of-the-infamous-feminist-victoria-woodhull_993/index.html',
    'https://books.toscrape.com/catalogue/the-boys-in-the-boat-nine-americans-and-their-epic-quest-for-gold-at-the-1936-berlin-olympics_992/index.html',
]

for link in lista_link:
    extract_data(link)




