# GTM/GA4 Testing Playground - Backend

FastAPI додаток для тестування Google Tag Manager (GTM) Server-Side та Google Analytics 4 (GA4) Measurement Protocol.

## Локальна розробка

### Встановлення

```bash
pip install -r requirements.txt
```

### Налаштування змінних оточення

Створіть файл `.env` в корені проекту:

```env
GA4_MEASUREMENT_ID=G-XXXXXXXXXX
GA4_API_SECRET=your_api_secret
CORS_ORIGINS=http://localhost:5173,http://localhost:3000
DEBUG=True
SERVER_HOST=0.0.0.0
SERVER_PORT=8000
```

### Запуск

```bash
python app.py
```

Або через uvicorn напряму:

```bash
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

API буде доступне на `http://localhost:8000`

### Документація API

Після запуску сервера документація доступна за адресами:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Деплой на Render.com

Проект налаштований для деплою на Render.com з використанням Docker.

### Передумови

- Репозиторій на GitHub/GitLab/Bitbucket
- Аккаунт на Render.com
- GA4 Measurement ID та API Secret (опціонально)

### Крок 1: Підключення репозиторію

1. Увійдіть в Render.com Dashboard
2. Натисніть "New +" → "Web Service"
3. Підключіть ваш репозиторій

### Крок 2: Налаштування сервісу

Налаштуйте наступні параметри:

- **Name**: `playground-gtm-ga4-backend`
- **Language**: `Docker`
- **Branch**: `main`
- **Region**: `Frankfurt (EU Central)` (або ваш регіон)
- **Root Directory**: (залиште порожнім)
- **Dockerfile Path**: `./Dockerfile`

### Крок 3: Environment Variables

Додайте наступні змінні оточення в розділі "Environment":

- `GA4_MEASUREMENT_ID` - ваш GA4 Measurement ID (наприклад: G-XXXXXXXXXX)
- `GA4_API_SECRET` - ваш GA4 API Secret (опціонально, якщо потрібна відправка до GA4)
- `CORS_ORIGINS` - дозволені джерела для CORS (наприклад: `https://your-frontend.onrender.com,http://localhost:5173`)
- `DEBUG` - режим відлагодження (`True` або `False`, за замовчуванням `False`)

**Примітка**: `PORT` встановлюється автоматично Render.com, не потрібно додавати вручну.

### Крок 4: Деплой

1. Натисніть "Create Web Service"
2. Render автоматично почне збірку Docker образу
3. Після успішної збірки сервіс буде доступний за URL, наданим Render

### Автоматичний деплой з render.yaml

Якщо ви використовуєте `render.yaml`, Render автоматично налаштує сервіс згідно з конфігурацією:

- Переконайтеся, що `render.yaml` знаходиться в корені репозиторію
- При створенні нового сервісу Render автоматично виявить файл
- Налаштування будуть застосовані автоматично

### Перевірка деплою

Після успішного деплою:

1. Відкрийте URL вашого сервісу
2. Перевірте health endpoint: `https://your-service.onrender.com/health`
3. Перевірте документацію API: `https://your-service.onrender.com/docs`
4. Перевірте, що GTM endpoint доступний: `https://your-service.onrender.com/gtm/collect`

## Локальне тестування Docker образу

Для тестування Docker образу локально:

```bash
# Збірка образу
docker build -t playground-gtm-ga4-backend .

# Запуск контейнера
docker run -p 8000:8000 \
  -e GA4_MEASUREMENT_ID=G-XXXXXXXXXX \
  -e GA4_API_SECRET=your_api_secret \
  -e CORS_ORIGINS=http://localhost:5173 \
  playground-gtm-ga4-backend
```

API буде доступне на `http://localhost:8000`

## Структура проекту

```
playground-gtm-ga4-backend/
├── Dockerfile              # Docker образ для production
├── app.py                 # Головний FastAPI додаток
├── config.py              # Конфігурація та змінні оточення
├── gtm_handler.py         # Обробка GTM подій та інтеграція з GA4
├── requirements.txt       # Python залежності
├── run.sh                 # Скрипт для запуску
└── README.md              # Документація
```

## API Endpoints

### `GET /`
Головна сторінка з інформацією про доступні endpoints.

### `GET /health`
Health check endpoint для моніторингу.

### `POST /gtm/collect`
Endpoint для GTM Server-Side container. Приймає події від GTM Server-Side та обробляє їх.

**Приклад запиту:**
```json
{
  "event_name": "page_view",
  "client_id": "123456789.1234567890",
  "page_path": "/home",
  "page_title": "Home Page"
}
```

### `GET /api/events?limit=100`
Отримати лог подій для тестування та аналізу.

**Параметри:**
- `limit` (опціонально): максимальна кількість подій (за замовчуванням 100)

### `POST /api/simulate`
Симуляція server-side події для тестування.

**Приклад запиту:**
```json
{
  "event_name": "custom_event",
  "data": {
    "custom_parameter": "value"
  }
}
```

### `DELETE /api/events`
Очистити лог подій.

## Технології

- **FastAPI** - сучасний веб-фреймворк для Python
- **Uvicorn** - ASGI сервер
- **Pydantic** - валідація даних
- **httpx** - HTTP клієнт для відправки подій до GA4
- **Docker** - контейнеризація
- **python-dotenv** - управління змінними оточення

## Ліцензія

MIT
