from bs4 import BeautifulSoup
import requests

url = 'https://homesensecreations-kenya.lovable.app/'

response = requests.get(url)
soup = BeautifulSoup(response.content, 'html.parser')

result = soup.find_all('div')
print(result)