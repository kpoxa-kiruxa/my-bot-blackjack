from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import random

cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]
user_cards = []
computer_cards = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Введи команду /play_game для начала игры")

async def play_game(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global user_cards, computer_cards
    user_cards = []
    computer_cards = []
    for _ in range(2):
        user_cards.append(random.choice(cards))
        computer_cards.append(random.choice(cards))
    await update.message.reply_text (f" Ваши карты {user_cards}, карты комрютера {computer_cards}" "Введи: /result для продолжения игры")

async def result(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global user_cards, computer_cards
    if (user_cards[0] + user_cards[1]) == 21:
        await update.message.reply_text("Ты выиграл (Blackjack)!")
    elif (computer_cards[0] + computer_cards[1]) == 21:
        await update.message.reply_text("Компьютер выиграл (Blackjack)!")
    else:
        await update.message.reply_text(f"Ваши карты: {user_cards} Карты компьютера: {computer_cards} /tuz")

async def tuz(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global user_cards
    if sum(user_cards) == 21 and len(user_cards) == 2:
        await update.message.reply_text("У вас Blackjack!")
    if 11 in user_cards and sum(user_cards) > 21:
        user_cards.remove(11)
        user_cards.append(1)
    await update.message.reply_text(f"Сумма ваших карт: {sum(user_cards)} Введи команду (/vibor Y) если хочешь добрать еще одну карту, или (/vibor N) если хватает")

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "ничья"
    elif computer_score == 0:
        return "компьютер выиграл (blackjack)"
    elif user_score == 0:
        return "ты выиграл (blackjack)"
    elif (user_cards[0] + user_cards[1]) > 21:
        return "ты проиграл (перебор)"
    elif (computer_cards[0] + computer_cards[1]) > 21:
        return "компьютер проиграл (перебор)"
    elif user_score > computer_score:
        return "ты победил"
    else:
        return "ты проиграл"

async def vibor(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global user_cards
    if not context.args:
        await update.message.reply_text("Используй: /vibor Y или /vibor N")
        return
    hit = str(context.args[0])
    if hit == 'Y':
        user_cards.append(random.choice(cards))
        await result(update, context)
    else:
        await zapros(update, context)

async def zapros(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    global computer_cards
    while (computer_cards[0] + computer_cards[1]) < 17:
            computer_cards.append(random.choice(cards))
    await update.message.reply_text(f'ИТОГ:')
    await update.message.reply_text(f'Ваши карты: {user_cards}')
    await update.message.reply_text(f'Карты компьютера: {computer_cards}')
    await update.message.reply_text(f'Для начала новой игры введите /play_game')

app = ApplicationBuilder().token("8317869484:AAGlw0VALnhjX8uDPp2E6uOJDhFb5ylibNE").build()
app.add_handler(CommandHandler("start", play_game))
app.add_handler(CommandHandler("result", result))
app.add_handler(CommandHandler("tuz", tuz))
app.add_handler(CommandHandler("vibor", vibor))
app.add_handler(CommandHandler("zapros", zapros)) 
app.run_polling()