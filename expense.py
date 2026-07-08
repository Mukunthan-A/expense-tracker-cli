from dataclasses import dataclass


@dataclass
class Expense:
    id: int
    amount: float
    category: str
    description: str
    date: str
    

    def to_dict(self) ->dict:
        return {
            "id": self.id,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data:dict) ->"Expense":
        return cls(
            id=data["id"],
            amount=data["amount"],
            category=data["category"],
            description=data["description"],
            date=data["date"]
        )
    def __str__(self) -> str:
        return f"Expense #{self.id}: {self.category} - ${self.amount} ({self.date})"