# This is a small project where I am extracting characters from Rick and Morty api and count of those character in each chapter

import pandas as pd
import requests

data = requests.get("https://rickandmortyapi.com/api/character")

print(data)
