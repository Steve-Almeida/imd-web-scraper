import requests
from bs4 import BeautifulSoup
import json

url = "https://www.imdb.com/chart/top/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/115.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Connection": "keep-alive"
}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.content, "html.parser")

scraped_movies = soup.find_all('h3', class_='ipc-title__text')
movies = []
for movie in scraped_movies:
    movie = movie.get_text()
    movies.append(movie)
    print(movie)

with open("scraped_movies.json", "w") as conn:
    json.dump(movies, conn, ensure_ascii=False, indent=4)
