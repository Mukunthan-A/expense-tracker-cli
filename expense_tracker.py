from typing import List, Optional
from expense import Expense


class ExpenseManager:

    def __init__(self):
        self.expenses: list[Expense] = []

    def add_expense(self, expense:Expense):
        self.expenses.append(expense)

    def delete_expense(self, expense_id):
        expense = self.find_expense(expense_id)
        if expense is not None:
            self.expenses.remove(expense)
            return True
        return False

    def get_all_expenses(self):
        return self.expenses

    def total_expenses(self):
        return sum(exp.amount for exp in self.expenses)

    def find_expense(self, expense_id):
        for expense in self.expenses:
            if expense.id == expense_id:
                return expense
        return None