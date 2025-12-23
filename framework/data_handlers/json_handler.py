import json
from typing import Dict, Any

class JSONHandler:
    @staticmethod
    def read_json(file_path: str) -> Dict[str, Any]:
        with open(file_path, 'r') as f:
            return json.load(f)

    @staticmethod
    def write_json(file_path: str, data: Any):
        with open(file_path, 'w') as f:
            json.dump(data, f, indent=4)
