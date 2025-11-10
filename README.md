# Current USD
Django приложение, которое предоставляет API для получения актуального курса доллара к рублю и истории последних запросов. Приложение интегрируется с внешним API курсов валют и обеспечивает соблюдение паузы между запросами.

## Основные функции
- Получение актуального курса USD/RUB через внешнее API
-  История 10 последних запросов с датами и временем
-  Пауза не менее 10 секунд между запросами к внешнему API
-  REST API в формате JSON
-  Кеширование запросов для оптимизации производительности

## Технологический стек
- Backend: Django 5.2.8
- База данных: PostgreSQL
- Кеширование: Django LocMemCache
- API: ExchangeRatesAPI (apilayer.com)
- Конфигурация: python-dotenv

## Установка и настройка
- Установка зависимостей
```commandline
poetry install
```
- Настройка базы данных
```commandline
# .env
SECRET_KEY=your-django-secret-key

# API настройки
CURRENCY_API_URL=https://api.apilayer.com/exchangerates_data
CURRENCY_API_KEY=your-api-key-here

# Настройки базы данных
DB_ENGINE=django.db.backends.postgresql
DB_NAME=current_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432
```
- Миграции базы данных
```commandline
python manage.py makemigrations 
python manage.py migrate
```
- Запуск сервера
```commandline
python manage.py runserver
```
Приложение будет доступно по адресу: http://127.0.0.1:8000/

Получение данных доступно по адресу: http://127.0.0.1:8000/get-current-usd/

## API Endpoints
### Получение текущего курса и истории
GET /get-current-usd/

Response:
```commandline
{
    "current_rate": "81.3021",
    "last_10_requests": [
        {
            "id": 1,
            "rate": "81.3021",
            "date_added": "2025-11-10T14:04:04.551663+00:00",
            "currency": "RUB"
        }
    ]
}
```
## Структура проекта
```commandline
config/                 # Django project configuration
    settings.py         # Основные настройки
    urls.py             # URL routing
current_usd/            # Основное приложение
    models.py           # Модель CurrencyRate
    views.py            # API views
    services.py         # Логика работы с API
    urls.py             # URLs приложения
    admin.py            # Админ-панель
.env                    # Переменные окружения
manage.py               # Django management script
```
## Модели данных
### CurrencyRate

Хранит историю запросов курсов валют:

- currency - код валюты (RUB)
- rate - курс к USD
- date_added - дата и время запроса

## Архитектурные решения
### Кеширование
- Используется in-memory кеширование Django
- Пауза 10 секунд между запросами к внешнему API
- При частых запросах данные берутся из базы данных

### Обработка ошибок
- Подробное логирование всех операций
- Обработка ошибок API с fallback на кешированные данные
- Валидация ответов внешнего API

## Мониторинг и логи
Приложение включает подробное логирование:

- Запросы к внешнему API
- Ошибки и исключения
- Операции с базой данных
- Информация о кешировании
