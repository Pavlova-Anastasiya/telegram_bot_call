"""
Модуль для запуска Telegram-бота по учету калорий.
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from os import getenv
from dotenv import load_dotenv

# Импортируем асинхронную функцию из файла nutrition.py
from nutrition import get_calories

# Загружаем переменные окружения
load_dotenv()
BOT_TOKEN = getenv("BOT_TOKEN")

# Настройка логирования
logging.basicConfig(level=logging.INFO)

# Инициализация бота и диспетчера
# В Алматы работаем напрямую без прокси!
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    """Приветственное сообщение."""
    await message.answer(
        f"Привет, {message.from_user.first_name}! 🍏\n"
        "Я помогу тебе узнать калорийность продуктов.\n"
        "Пример запроса: '100g apple' или '2 eggs'."
    )


@dp.message()
async def handle_message(message: types.Message):
    """Обработчик сообщений с вызовом API."""
    # Отправляем статус "печатает...", чтобы пользователь видел активность
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")

    # Ждем ответа от функции из nutrition.py
    result = await get_calories(message.text)

    # Отправляем результат пользователю
    await message.answer(result)


async def main():
    """Запуск процесса опроса Telegram."""
    print("Бот успешно запущен! 🚀")
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот выключен пользователем")