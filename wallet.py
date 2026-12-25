class Wallet:
    """Bitta foydalanuvchining hamyoni."""

    def __init__(self):
        self._items = []

    def add(self, transaction):
        self._items.append(transaction)

    def balance(self):
        return sum(
            item.signed_amount()
            for item in self._items
        )

    def last(self, n=5):
        return self._items[-n:]

    def remove_last(self):
        if not self._items:
            return None

        return self._items.pop()

    def expenses_by_category(self):
        result = {}

        for item in self._items:
            if item.kind == "expense":
                if item.category not in result:
                    result[item.category] = 0

                result[item.category] += item.amount

        return result

    def to_list(self):
        return [
            item.to_dict()
            for item in self._items
        ]
