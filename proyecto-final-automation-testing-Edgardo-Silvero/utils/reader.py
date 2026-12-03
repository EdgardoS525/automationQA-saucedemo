import csv
import json

def read_users_csv():
    with open("proyecto-final-automation-testing-Edgardo-Silvero/data/users.csv",newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)

def read_productos_json():
    with open("proyecto-final-automation-testing-Edgardo-Silvero/data/products.json") as file:
        return json.load(file)
