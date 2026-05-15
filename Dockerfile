# Используем стабильную версию Python 3.12 на базе легкого Debian (slim)
FROM python:3.12-slim

# Устанавливаем рабочую директорию внутри контейнера
WORKDIR /app

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем библиотеки без кэширования, чтобы уменьшить размер образа
RUN pip install --no-cache-dir -r requirements.txt

# Копируем остальные файлы проекта (main.py, nutrition.py, папка tests)
COPY . .

# Команда для запуска бота
CMD ["python", "main.py"]