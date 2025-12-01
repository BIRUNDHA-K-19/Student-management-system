import json, os

class FileManager:
    """Handles loading and saving JSON data."""

    def __init__(self, file_name: str = "students.json") -> None:
        self.file: str = file_name

    def load(self) -> dict:
        """Load JSON data from file."""
        if not os.path.exists(self.file):
            return {}
        try:
            with open(self.file, "r") as f:
                return json.load(f)
        except Exception:
            return {}

    def save(self, data: dict) -> None:
        """Save data (dictionary) to JSON file."""
        with open(self.file, "w") as f:
            json.dump(data, f, indent=2)
