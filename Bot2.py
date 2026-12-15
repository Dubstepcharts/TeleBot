import os
import telebot
from telebot import types
from dotenv import load_dotenv
 
load_dotenv()
bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))
 
# Хранилище: poll_id -> {user_id: option_id}
poll_results = {}
# Хранилище: poll_id -> {option_id: текст варианта}
poll_options = {}

@bot.message_handler(commands=["menu"])
def cmd_menu(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)

    btn1 = types.KeyboardButton("🌍 Подобрать тур")
    btn2 = types.KeyboardButton("✈️ Авиабилеты")
    btn3 = types.KeyboardButton("🏨 Отели")
    btn4 = types.KeyboardButton("🔥 Горящие туры")
    btn5 = types.KeyboardButton("👨‍💼 Менеджер")
    btn6 = types.KeyboardButton("ℹ️ О компании")

    markup.add(btn1, btn2)
    markup.add(btn3, btn4)
    markup.add(btn5, btn6)
    markup.add(btn7, btn8)

    bot.send_message(
        message.chat.id,
        "✈️ Добро пожаловать в наше авиаагентство!\n\n"
        "Выберите интересующий вас раздел:",
        reply_markup=markup
    )

@bot.message_handler(commands=["poll"])
def send_poll(message):
    sent = bot.send_poll(
    chat_id=message.chat.id,
    question="Какой твой любимый язык программирования?",
    options=["Python 🐍", "JavaScript 🌐", "C++ ⚙️", "Java ☕", "Другой"],
    is_anonymous=False,
    allows_multiple_answers=False,
    )
    sent1 = bot.send_poll(
        chat_id=message.chat.id,
        question="Какой твой любимый язык программирования?",
        options=["Python 🐍", "JavaScript 🌐", "C++ ⚙️", "Java ☕", "Другой"],
        is_anonymous=False,
        allows_multiple_answers=False,
        )
    poll = sent.poll
    # Запоминаем опрос
    poll_results[poll.id] = {}
    poll_options[poll.id] = {opt.id: opt.text for opt in poll.options}

@bot.poll_answer_handler()
def handle_poll_answer(poll_answer):
    """Вызывается каждый раз, когда пользователь голосует или меняет голос."""
    poll_id = poll_answer.poll_id
    user_id = poll_answer.user.id
    # option_ids — список (для одиночного выбора будет 1 элемент, для пустого — [])
    option_ids = poll_answer.option_ids
 
    if poll_id not in poll_results:
        poll_results[poll_id] = {}
 
    if option_ids:
        poll_results[poll_id][user_id] = option_ids[0]
    else:
        # Пользователь отозвал голос
        poll_results[poll_id].pop(user_id, None)
@bot.message_handler(commands=["results"])
def show_results(message):
    if not poll_results:
        bot.send_message(message.chat.id, "Опросов пока не было.")
        return
 
    lines = ["📊 Результаты опросов:\n"]
    for poll_id, votes in poll_results.items():
        lines.append(f"Опрос {poll_id}:")
        counts = {}
        for opt_id in votes.values():
            text = poll_options[poll_id].get(opt_id, "?")
            counts[text] = counts.get(text, 0) + 1
        for text, cnt in counts.items():
            lines.append(f"  • {text}: {cnt}")
        lines.append("")
    
    bot.send_message(message.chat.id, "\n".join(lines))

@bot.message_handler(commands=["start"])
def cmd_start(message):
    bot.send_message(message.chat.id, "Напиши /poll чтобы проголосовать, /results — итоги.")
 
bot.infinity_polling()