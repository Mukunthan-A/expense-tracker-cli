import json
from expense import Expense

class FileHandler:

    def save(self, filename: str, expenses: list[Expense]):
        data_to_save = [expense.to_dict() for expense in expenses]
        
        with open(filename, 'w', encoding='utf-8') as file:
            json.dump(data_to_save, file, indent=4)

    def load(self, filename:str):
        try:
         with open(filename, 'r', encoding='utf-8') as file:
            raw_data= json.load(file)
         return [Expense.from_dict(item) for item in raw_data]
        
        except (FileNotFoundError, json.JSONDecodeError):
            return []
        