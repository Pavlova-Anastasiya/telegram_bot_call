import pytest
import re  # Импортируем регулярные выражения
from aioresponses import aioresponses
from nutrition import get_calories


@pytest.mark.asyncio
async def test_get_calories_success():
    """Проверяем успешный запрос калорий"""
    # Создаем шаблон: любой URL, начинающийся с адреса API Edamam
    pattern = re.compile(r'^https://api\.edamam\.com/api/nutrition-details.*')

    with aioresponses() as m:
        # Теперь m.post поймает запрос даже с ключами в URL
        m.post(pattern, payload={'calories': 200}, status=200)

        result = await get_calories("2 eggs")
        assert "200 калорий" in result


@pytest.mark.asyncio
async def test_get_calories_not_found():
    """Проверяем реакцию на ошибку API"""
    pattern = re.compile(r'^https://api\.edamam\.com/api/nutrition-details.*')

    with aioresponses() as m:
        m.post(pattern, status=404)

        result = await get_calories("unknown item")
        assert "Не удалось распознать продукт" in result