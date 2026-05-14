import json

path = "books.json"

with open(path, "r", encoding="utf-8") as file:
    data = json.load(file)
print(data)

book = [{
     "name": "От нерадивого аристократа до усердного гения ",
     "author": "Li Deung Byeol",
     "year": 2020
}]

with open(path, "w", encoding="utf-8") as file:
    json.dump(book, file)
    
with open(path, "w", encoding="utf-8") as file:
    json.dump(book, file, indent=4, ensure_ascii=False)

