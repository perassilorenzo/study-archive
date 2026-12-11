import requests
from bs4 import BeautifulSoup 

url = 'http://web-16.challs.olicyber.it/'

print(requests.get(url).text)


def find_link(url):
    soup = BeautifulSoup(requests.get(url).text, 'html.parser')
    for link in soup.find_all('a'):
        href = link.get('href')
        if href:
            # print(href)
            h1 = soup.find("h1")
            print(h1.get_text(strip=True))
            
            find_link(url + href)

find_link(url)