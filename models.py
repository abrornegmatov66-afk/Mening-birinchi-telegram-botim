from datetime import date


class Transaction:
    """Kirim va chiqim uchun umumiy class."""

    kind = "transaction"

    def __init__(self, amount, category, day=None):

        if amount <= 0:
            raise ValueError("Summa 0 dan katta bo'lsin")

        self.amount = amount
        self.category = category
        self.day = day or date.today().isoformat()

    def signed_amount(self):
        return 0

    def to_dict(self):
        return {
            "kind": self.kind,
            "amount": self.amount,
            "category": self.category,
            "day": self.day
        }


class Income(Transaction):
    """Kirim classi."""

    kind = "income"

    def signed_amount(self):
        return self.amount


class Expense(Transaction):
    """Chiqim classi."""

    kind = "expense"

    def signed_amount(self):
        return -self.amount