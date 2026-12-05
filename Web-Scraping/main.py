import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"

headers = {
    "User-Agent": "JobRadar/1.0 (contact: your-email@example.com)"
}

response = requests.get(url, headers=headers, timeout=20)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", class_="wikitable")

column_data = table.find_all("tr")

headers_data = [
    th.text.strip()
    for th in column_data[0].find_all(["th", "td"])
]

df = pd.DataFrame(columns=headers_data)

for row in column_data[1:]:
    row_data = row.find_all("td")
    individual_data = [data.text.strip() for data in row_data]

    if len(individual_data) == len(df.columns):
        df.loc[len(df)] = individual_data

print(df.head())

df.to_csv("largest_companies.csv", index=False)