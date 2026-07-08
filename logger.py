import logging


logging.basicConfig(
    filename="expense.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class Logger:

    @staticmethod
    def added(expense):
        logging.info(f"ADDED: Expense '{expense.description}' - ${expense.amount} (ID: {expense.id})")

    @staticmethod
    def deleted(expense_id):
        logging.info(f"DELETED: Expense with ID {expense_id} was removed.")