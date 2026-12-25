
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

from config import BOT_TOKEN
from models import Income, Expense
from storage import Storage

storage = Storage()


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum! Hamyon botiga xush kelibsiz! 💰\n\n"
        "Buyruqlar:\n"
        "/kirim 500000 oylik\n"
        "/chiqim 25000 ovqat\n"
        "/balans"
    )


async def kirim(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        amount = int(context.args[0])
        category = " ".join(context.args[1:])

        if not category:
            raise ValueError

        wallet = storage.load(update.effective_user.id)
        wallet.add(Income(amount, category))
        storage.save(update.effective_user.id, wallet)

        await update.message.reply_text(
            f"✅ {amount} so'm kirim qo'shildi: {category}"
        )

    except (ValueError, IndexError):
        await update.message.reply_text(
            "❌ Noto'g'ri format!\n"
            "Masalan: /kirim 500000 oylik"
        )


async def chiqim(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        amount = int(context.args[0])
        category = " ".join(context.args[1:])

        if not category:
            raise ValueError

        wallet = storage.load(update.effective_user.id)
        wallet.add(Expense(amount, category))
        storage.save(update.effective_user.id, wallet)

        await update.message.reply_text(
            f"✅ {amount} so'm chiqim qo'shildi: {category}"
        )

    except (ValueError, IndexError):
        await update.message.reply_text(
            "❌ Noto'g'ri format!\n"
            "Masalan: /chiqim 25000 ovqat"
        )


async def balans(update: Update, context: ContextTypes.DEFAULT_TYPE):
    wallet = storage.load(update.effective_user.id)
    total = wallet.balance()

    await update.message.reply_text(
        f"💰 Sizning joriy balansingiz: {total} so'm"
    )
async def hisobot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    wallet = storage.load(update.effective_user.id)
    expenses = wallet.expenses_by_category()

    if not expenses:
        await update.message.reply_text(
            "Hozircha xarajatlar mavjud emas."
        )
        return

    total = sum(expenses.values())

    text = "📊 XARAJATLAR HISOBOTI\n\n"

    for category, amount in expenses.items():
        text += f"▪️ {category}: {amount} so'm\n"

    text += f"\n💸 Jami xarajat: {total} so'm"

    await update.message.reply_text(text)

async def tarix(update: Update, context: ContextTypes.DEFAULT_TYPE):
    wallet = storage.load(update.effective_user.id)
    transactions = wallet.last(5)

    if not transactions:
        await update.message.reply_text(
            "Hozircha operatsiyalar mavjud emas."
        )
        return

    text = "📜 OXIRGI OPERATSIYALAR\n\n"

    for i, item in enumerate(reversed(transactions), start=1):
        if item.kind == "income":
            emoji = "🟢 Kirim"
        else:
            emoji = "🔴 Chiqim"

        text += (
            f"{i}. {emoji}: {item.amount} so'm\n"
            f"   Kategoriya: {item.category}\n"
            f"   Sana: {item.day}\n\n"
        )

    await update.message.reply_text(text)


async def ochirish(update: Update, context: ContextTypes.DEFAULT_TYPE):
    wallet = storage.load(update.effective_user.id)

    removed = wallet.remove_last()

    if removed is None:
        await update.message.reply_text(
            "❌ O'chirish uchun operatsiya mavjud emas."
        )
        return

    storage.save(update.effective_user.id, wallet)

    await update.message.reply_text(
        f"✅ Oxirgi operatsiya o'chirildi!\n"
        f"Summa: {removed.amount} so'm\n"
        f"Kategoriya: {removed.category}"
    )



def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("kirim", kirim))
    app.add_handler(CommandHandler("chiqim", chiqim))
    app.add_handler(CommandHandler("balans", balans))
    app.add_handler(CommandHandler("hisobot", hisobot))
    app.add_handler(CommandHandler("tarix", tarix))
    app.add_handler(CommandHandler("ochirish", ochirish))

    print("Hamyon Bot ishga tushdi!")
    app.run_polling()


if __name__ == "__main__":
    main()
