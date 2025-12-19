import json
import os
from datetime import datetime

class DataHandler:
    def __init__(self, storage_file="requirements_data.json"):
        self.storage_file = storage_file

    def save_requirements(self, requirements_text: str):
        """
        Saves the analyzed requirements to a JSON file.
        """
        entry = {
            "timestamp": datetime.now().isoformat(),
            "requirements": requirements_text
        }
        
        data = []
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, "r") as f:
                    data = json.load(f)
            except json.JSONDecodeError:
                data = []
        
        data.append(entry)
        
        with open(self.storage_file, "w") as f:
            json.dump(data, f, indent=4)

    def load_requirements(self):
        """
        Loads all saved requirements.
        """
        if os.path.exists(self.storage_file):
            try:
                with open(self.storage_file, "r") as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []
