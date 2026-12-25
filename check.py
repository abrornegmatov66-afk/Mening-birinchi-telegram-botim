from models import Income, Expense
from wallet import Wallet
from storage import Storage


w = Wallet()

w.add(Income(500000, "oylik"))
w.add(Expense(25000, "ovqat"))
w.add(Expense(12000, "transport"))
w.add(Expense(18000, "ovqat"))


assert w.balance() == 445000

assert w.expenses_by_category() == {
    "ovqat": 43000,
    "transport": 12000
}


s = Storage("test.json")
s.save(1, w)

assert s.load(1).balance() == 445000


w.remove_last()

assert w.balance() == 463000


print("Hammasi to'g'ri!")