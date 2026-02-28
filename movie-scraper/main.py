import requests
from bs4 import BeautifulSoup
import re

URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

response = requests.get(URL)
soup = BeautifulSoup(response.content, "html.parser")

all_movies = soup.find_all(name="h3", class_="title")

movie_titles = [movie.getText() for movie in all_movies]
movies = movie_titles[::-1]

with open("movies.txt", "w", encoding="utf-8") as file:
    for i, movie in enumerate(movies, start=1):
        # Remove existing number and separator (e.g., "1) ", "12: ")
        clean_title = re.sub(r'^\d+[):]\s*', '', movie)
        file.write(f"{i}) {clean_title}\n")
