# 🍏 Nutrition Telegram Bot (aiogram 3.x)

Асинхронный Telegram-бот для мгновенного получения информации о калорийности продуктов.
Проект разработан на Python 3.12 и полностью контейнеризирован с помощью Docker.

## 🚀 Основные возможности
* Поиск по базе продуктов: Использует Edamam Food Database API.
* Нечеткий поиск: Бот понимает запросы даже с небольшими опечатками (например, aple вместо apple).
* Asynchronous Stack: Высокая производительность благодаря aiogram 3 и aiohttp.
* Docker Ready: Простой запуск в любой среде одной командой.
* Unit Testing: Логика API покрыта тестами с использованием pytest и aioresponses.

## 🛠 Стек технологий
* Язык: Python 3.12
* Библиотеки: aiogram 3.x, aiohttp, python-dotenv
* DevOps: Docker, Docker Compose
* Тестирование: Pytest, aioresponses
* Окружение: Разработка велась на Linux (ASUS Vivobook).

## 📦 Инструкция по запуску

### 1. Клонирование репозитория
git clone https://github.com/твой_ник/Telegram_bot_call.git
cd Telegram_bot_call/bot

### 2. Настройка переменных окружения
Создайте файл .env в папке bot и добавьте ваши ключи:
BOT_TOKEN=your_telegram_bot_token
NUTRITION_APP_ID=your_edamam_id
NUTRITION_APP_KEY=your_edamam_key

### 3. Запуск через Docker (рекомендуется)
docker build -t calorie_bot .
docker run --env-file .env calorie_bot

### 4. Локальный запуск (без Docker)
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py

## 🧪 Запуск тестов
Для проверки стабильности работы приложения выполните:
python3 -m pytest tests/

![Logo](img/bot.png)
