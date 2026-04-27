import logging
import random
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor

TOKEN = 8679355582:AAEIgSjssNrOYSsDd_J-8lcuFE51etaa32E

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

# кнопка
kb = ReplyKeyboardMarkup(resize_keyboard=True)
kb.add(KeyboardButton("Ок"))

# база ответов
responses = {
    "привет": [
        "йо 👋",
        "здарова 😎",
        "привет, как жизнь?"
    ],
    "как дела": [
        "норм, живу 😄 а ты?",
        "пойдет, не жалуюсь",
        "всё стабильно, ты как?"
    ],
    "бот": [
        "я тут, не сплю 😏",
        "чекаю чат 👀",
        "работаю 24/7 💪"
    ]
}

def get_response(text):
    text = text.lower()
    for key in responses:
        if key in text:
            return random.choice(responses[key])
    return "хз что ответить 🤔 попробуй по-другому"

@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer("Здарова 👋 Жмякни кнопку 👇", reply_markup=kb)

@dp.message_handler()
async def reply(msg: types.Message):
    answer = get_response(msg.text)
    await msg.answer(answer)

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
