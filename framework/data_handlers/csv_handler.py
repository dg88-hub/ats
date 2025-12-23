import csv
from typing import List, Dict

class CSVHandler:
    def read_csv(self, file_path: str) -> List[Dict]:
        with open(file_path, mode='r') as f:
            reader = csv.DictReader(f)
            return list(reader)

    def write_csv(self, file_path: str, data: List[Dict]):
        if not data:
            return
        keys = data[0].keys()
        with open(file_path, mode='w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(data)
