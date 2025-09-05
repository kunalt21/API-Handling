# This is a small project where I am extracting characters from Rick and Morty api and count of those character in each chapter

import pandas as pd
import requests

base_url = "https://rickandmortyapi.com/api/"
endpoint = "character"


def mainrequest(base_url, endpoint, x):
    return requests.get(base_url + endpoint + f"?page={x}").json()


def getpages(response):
    return response["info"]["pages"]


def parse_json(response):
    charlist = []
    for item in response["results"]:
        char = {
            "name": item["name"],
            "episode": len(item["episode"]),
        }
        charlist.append(char)
    return charlist


mainlist = []
data = mainrequest(base_url, endpoint, 1)
for x in range(1, getpages(data) + 1):
    mainlist.extend(parse_json(mainrequest(base_url, endpoint, x)))

df = pd.DataFrame(mainlist)
df.sort_values(by=["episode"], ascending=False)
df.to_csv("df.csv", index=False)
# print(getpages(data))
