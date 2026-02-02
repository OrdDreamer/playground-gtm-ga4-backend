# Використовуємо офіційний образ Python 3.12
FROM python:3.12-slim

# Встановлюємо робочу директорію
WORKDIR /app

# Встановлюємо змінні оточення
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Встановлюємо системні залежності (якщо потрібно)
RUN apt-get update && apt-get install -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Копіюємо файл залежностей
COPY requirements.txt .

# Встановлюємо Python залежності
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Копіюємо код додатку
COPY . .

# Відкриваємо порт (Render.com автоматично встановить PORT)
EXPOSE 8000

# Команда запуску через uvicorn
# Використовуємо PORT зі змінної оточення (Render.com встановлює автоматично)
# Якщо PORT не встановлено, використовується значення з config.py (8000)
CMD uvicorn app:app --host 0.0.0.0 --port ${PORT:-8000}
