from bs4 import BeautifulSoup #importando a biblioteca para fazer o webscraping
import requests # importando a biblioteca para fazer requisições

link = 'https://coinmarketcap.com/'# link do site que queremos fazer o webscraping
requisicao = requests.get(link) #fazendo a requisição
site = BeautifulSoup(requisicao.text, "html.parser") #criando um objeto do tipo BeautifulSoup 
#para analisar o HTML do site

import re # importa a bilioteca para  
  

tbody = site.find("tbody")
linhas = tbody.find_all("tr")
for linha in linhas:
  nome_tag = linha.select_one(".coin-item-name")
  preco_tag = linha.find(string=re.compile(r"\$\d"))
  if nome_tag and preco_tag:
    print(nome_tag.text.strip(), preco_tag.strip())
