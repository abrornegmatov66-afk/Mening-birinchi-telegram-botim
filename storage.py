import json

from models import Income, Expense
from wallet import Wallet


TYPES = {
    "income": Income,
    "expense": Expense
}


class Storage:

    def __init__(self, path="data.json"):
        self.path = path

    def _read(self):
        try:
            with open(self.path, "r", encoding="utf-8") as file:
                return json.load(file)

        except FileNotFoundError:
            return {}

        except json.JSONDecodeError:
            return {}

    def load(self, user_id):
        wallet = Wallet()

        data = self._read()

        for item in data.get(str(user_id), []):
            cls = TYPES[item["kind"]]

            wallet.add(
                cls(
                    item["amount"],
                    item["category"],
                    item["day"]
                )
            )

        return wallet

    def save(self, user_id, wallet):
        data = self._read()

        data[str(user_id)] = wallet.to_list()

        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(
                data,
                file,
                ensure_ascii=False,
                indent=4
            )