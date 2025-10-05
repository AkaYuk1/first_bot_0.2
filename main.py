# импортируем все нужное
from aiogram import Bot, Dispatcher, types
import os
import random
import asyncio
from aiogram.filters import Command
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# добовлем токен для иницилизации бота и добовляем диспечер
TOKEN = os.getevn("TOKEN")
if not TOKEN:
    raise ValueError("не найдет TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

# список фраз
phrases = [
    "fuck your mather",
    "I'll fuck you",
    "I'll shove it down your throat"
]

# создаем клавиатуру с 2 кнопками на одной строке
keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="random"), # текст на кнопке
            KeyboardButton(text="echo"),

        ]
    ],
    resize_keyboard=True
)

# переменная которая включает и выключает эхо
echo_mod = False

# добавляет клавиатуру на команду старт
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "enter: ",
        reply_markup=keyboard
    )

# обработка нажатий на клавиатуру
@dp.message(lambda m: m.text in ["random", "echo"])
async def handle_buttons(message: types.Message):
    global echo_mod

    if message.text == "random":
        await message.answer(random.choice(phrases))
    elif message.text == "echo":
        echo_mod = not echo_mod
        status = "включён" if echo_mod else "выключен"
        await message.answer(f"Режим эхо {status}!")

# проверяет включен ли эхо, если да то копирует твой текст
@dp.message(lambda m: echo_mod and m.text not in ["random", "echo"])
async def echo_message(message: types.Message):
    if echo_mod:
        await message.answer(message.text)

# запуск бота
async def main():
    await dp.start_polling(bot)

# финальный запуск бота
if __name__ == "__main__":
    asyncio.run(main())