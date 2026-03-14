import csv
import json
import yaml
from pathlib import Path


class DataLoader:

    @staticmethod
    def load_json(file_name):
        data_path = Path(__file__).resolve().parents[2] / "test_data" / file_name
        with open(data_path, "r", encoding="utf-8") as file:
            return json.load(file)

    @staticmethod
    def load_yaml(file_name):
        data_path = Path(__file__).resolve().parents[2] / "test_data" / file_name
        with open(data_path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    @staticmethod
    def load_csv(file_name):
        data_path = Path(__file__).resolve().parents[2] / "test_data" / file_name
        with open(data_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            return list(reader)
