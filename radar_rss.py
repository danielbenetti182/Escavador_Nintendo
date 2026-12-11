import requests
from bs4 import BeautifulSoup

url_feed = "https://www.adrenaline.com.br/feed/"
resposta = requests.get(url_feed)
resposta.encoding = "utf-8"

soup = BeautifulSoup(resposta.text, "xml")

#lendo todos os blocos <item> do adrenaline
itens = soup.find_all("item")

keywords = ["nintendo", "mario", "zelda", "kirby", "jogo", "pokemon", "tga", "game awards", "gta"]

for item in itens:
    title = item.find("title").text.strip()
    link = item.find("link").text.strip()
    word_lowercase = title.lower() #Convertendo o título para minúsculo

    #Verifica se alguma palavra-chave aparece dentro do título
    for word in keywords:
        if word in word_lowercase:
            print(f"Encontrado: [{word.upper()}]: {title}")
            print(f"Link: {link}\n")
            break

