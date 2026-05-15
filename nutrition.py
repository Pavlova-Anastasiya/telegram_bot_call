import aiohttp
from os import getenv
from dotenv import load_dotenv

load_dotenv()

APP_ID = getenv("NUTRITION_APP_ID")
APP_KEY = getenv("NUTRITION_APP_KEY")


async def get_calories(query):
    # API Edamam любит этот эндпоинт для простых текстовых запросов
    url = "https://api.edamam.com/api/food-database/v2/parser"

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "ingr": query
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, params=params) as response:
            if response.status == 200:
                data = await response.json()

                # Проверяем, нашел ли API хоть какой-то продукт
                if data.get("hints"):
                    # Берем первый найденный продукт и его калории на 100г
                    food = data["hints"][0]["food"]
                    calories = food.get("nutrients", {}).get("ENERC_KCAL", 0)
                    label = food.get("label", "Product")
                    return f"В 100г '{label}' примерно {calories:.2f} калорий."
                else:
                    return "I couldn't find that product. Please try something like 'apple' or 'pizza'."
            else:
                # Если API вернул ошибку (например, 401 или 403)
                return f"API Error: {response.status}. Please check keys."