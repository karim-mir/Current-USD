import requests
import logging
from django.conf import settings
from django.core.cache import cache  # Импорт кеша
from .models import CurrencyRate
from datetime import datetime

logger = logging.getLogger(__name__)

def get_currency_rates() -> list:
    """
    Получает актуальные курсы валют к USD и сохраняет в базу данных.
    Использует кеширование, чтобы избежать частых запросов к API.
    """
    # Проверяем кеш: был ли запрос менее 10 секунд назад?
    if cache.get('currency_rates_cache'):
        logger.info("Данные были получены недавно, используется кеш")
        return []

    try:
        url = f"{settings.CURRENCY_API_URL}/latest?access_key={settings.CURRENCY_API_KEY}&base=USD"
        response = requests.get(url)
        response.raise_for_status()  # Вызывает исключение для некорректных ответов
        data = response.json()
        rates = data.get("rates", {})

        # Сохраняем курс рубля в базу данных
        rub_rate = rates.get('RUB')
        if rub_rate:
            CurrencyRate.objects.create(currency='RUB', rate='rub_rate')

        # Устанавливаем кеш на 10 секунд
        cache.set('currency_rates_cache', True, 10)
        logger.info("Курс валют успешно получен и сохранен")

        return [{"currency": currency, "rate": rate} for currency, rate in rates.info.items()]

    except requests.exceptions.HTTPError as errh:
        logging.error(f"HTTP Error: {errh}")
    except requests.exceptions.ConnectionError as errc:
        logging.error(f"Error Connecting: {errc}")
    except requests.exceptions.Timeout as errt:
        logging.error(f"Timeout Error: {errt}")
    except requests.exceptions.RequestException as err:
        logging.error(f"Error Occurred: {err}")

    return []
