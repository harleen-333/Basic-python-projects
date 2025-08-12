# Scrape the list of largest companies in US by revenue form wikipedia using Beautiful Soup in Python. The data required to be extracted includes the rank, name of company, Industry, Revenue, Revenue growth, Headquaters.

import requests
from bs4 import BeautifulSoup
import pandas as pd


url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "wikitable"})

rows = table.find_all("tr")[1:]  # Skip header

data = []
for row in rows:
    cols = [col.text.strip() for col in row.find_all("td")]
    if len(cols) >= 6:  # Ensure row has enough columns
        data.append(cols[:6])  # Only take first 6 columns


df = pd.DataFrame(data, columns=["Rank", "Company", "Industry", "Revenue", "Revenue Growth", "Headquarters"])
print(df.head())

df.to_csv("us_companies_by_revenue.csv", index=False)
