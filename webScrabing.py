import  requests
from bs4 import BeautifulSoup

#url
url = "https://books.toscrape.com/"

resposta = requests.get(url)
resposta.encoding = "utf-8"

site = BeautifulSoup(resposta.text, 'html.parser')

informacoes = site.find_all("article",class_="product_pod")

for x in informacoes:
    #busca o nome do livro
    nome = x.h3.a["title"]
    print(nome)

    #busca o preço do livro
    preco = x.find("p",class_="price_color").text.strip()
    print(preco)

    #busca se o livro está em estoque// o .strip() retira os espaços
    estoque = x.find("p",class_="instock availability").text.strip()
    print(estoque)