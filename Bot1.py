
import os
import telebot
from dotenv import load_dotenv
 
# Загружаем переменные из .env в окружение
load_dotenv()
 
# Читаем токен из окружения
TOKEN = os.getenv("BOT_TOKEN")
 
# Проверка: а токен вообще нашёлся?
if not TOKEN:
    raise ValueError("Токен не найден! Проверь файл .env")
 
# Создаём объект бота
bot = telebot.TeleBot(TOKEN)

# Обработчик команды /start
@bot.message_handler(commands=["start"])
def cmd_start(message):
    name = message.from_user.first_name
    bot.send_message(message.chat.id, f"Привет, {name}! 👋 Я твой первый бот.")
 
# Обработчик команды /help
@bot.message_handler(commands=["help"])
def cmd_help(message):
    bot.send_message(
    message.chat.id,
    "Я умею:\n"
    "/start — поздороваться\n"
    "/help — эта справка\n"
    "/about — информация о боте\n"
    "/help_tour — помощь в выборе тура\n"
    "/id — показывает твой код аккаунта\n\n"
    "Или напиши мне любой тек")

# Обработчик команды /about
@bot.message_handler(commands=["about"])
def cmd_about(message):
    bot.send_message(
    message.chat.id,
    "🤖 Мой первый бот\n"
    "Версия: 1.0\n"
    "Сделан на библиотеке telebot\n"
    f"Твой ID: {message.from_user.id}"
    )


@bot.message_handler(commands=["id"])
def cmd_id(message):
    bot.send_message(
    message.chat.id,
    f"Твой ID: {message.from_user.id}"
    )

@bot.message_handler(commands=["help_tour"])
def cmd_help_tour(message):
    bot.send_message(
        message.chat.id,
        "✈️ Помощь в выборе тура\n\n"
        "Не знаете, куда отправиться отдыхать? Мы поможем!\n\n"
        "🌍 Популярные направления:\n"
        "🇹🇷 Турция — семейный отдых\n"
        "🇦🇪 ОАЭ — комфорт и развлечения\n"
        "🇪🇬 Египет — море и экскурсии\n"
        "🇹🇭 Таиланд — экзотика и приключения\n"
        "🇲🇻 Мальдивы — спокойный отдых\n\n"
        "📋 Для подбора тура укажите:\n"
        "1. Желаемую страну\n"
        "2. Количество туристов\n"
        "3. Примерный бюджет\n"
        "4. Желаемые даты поездки\n\n"
        "💬 Наш менеджер поможет подобрать "
        "подходящий вариант!\n\n"
        "Спасибо, что выбираете SunRise! ❤️"
    )    
# Обработчик любого текста (эхо-бот)
# ВАЖНО: этот хендлер должен быть ПОСЛЕДНИМ, иначе перехватит все команды!

@bot.message_handler(content_types=["text"])
def echo(message):
    bot.send_message(message.chat.id, f"Ты написал: {message.text}")
 
# Запуск бота
print("Бот запущен ✅")
print("Нажми Ctrl+C для остановки")
bot.infinity_polling()