import csv
import json

from config import settings


def read_json(file_name):
    with open(settings.DATA_DIR / file_name, encoding="utf-8") as file:
        return json.load(file)


def read_csv(file_name):
    with open(settings.DATA_DIR / file_name, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))
