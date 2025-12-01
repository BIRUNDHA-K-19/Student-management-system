import json
from typing import List, Dict

class StorageManager:

    def __init__(self, json_path: str):
        self.json_path = json_path

    def load(self) -> List[Dict]:
        try:
            with open(self.json_path, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return []  

    def save(self, data: List[Dict]) -> None:
        with open(self.json_path, "w") as f:
            json.dump(data, f, indent=2)

    def append(self, student: Dict) -> None:
        data = self.load()
        data.append(student)
        self.save(data)
