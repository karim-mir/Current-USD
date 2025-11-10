import logging
import time

import requests
from django.conf import settings

from .models import CurrencyRate

logger = logging.getLogger(__name__)

# Глобальная переменная для хранения времени последнего запроса (для простоты)
_last_api_call_time = 0


def get_currency_rates():
    """
    Получает актуальные курсы валют к USD и сохраняет в базу данных.
    Использует кеширование, чтобы избежать частых запросов к API.
    """
    global _last_api_call_time

    # Проверяем, прошло ли 10 секунд с последнего запроса
    current_time = time.time()
    time_since_last_call = current_time - _last_api_call_time

    if time_since_last_call < 10 and _last_api_call_time > 0:
        logger.info(
            f"⏰ Прошло только {time_since_last_call:.1f} секунд - используем кеш"
        )
        return []

    try:
        logger.info("🔄 Начинаем запрос к API курсов валют...")

        url = f"{settings.CURRENCY_API_URL}/latest"
        headers = {"apikey": settings.CURRENCY_API_KEY}
        params = {"base": "USD"}

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()
        data = response.json()

        if data.get("success", False):
            rates = data.get("rates", {})

            # Сохраняем курс рубля в базу данных
            rub_rate = rates.get("RUB")
            logger.info(f"💰 Курс RUB: {rub_rate}")

            if rub_rate:
                # Создаем запись в базе данных
                currency_rate = CurrencyRate.objects.create(
                    currency="RUB", rate=rub_rate
                )
                logger.info(f"💾 Курс сохранен в БД с ID: {currency_rate.id}")

                # Обновляем время последнего запроса
                _last_api_call_time = current_time
                logger.info(
                    f"✅ Время запроса обновлено, следующий запрос через 10 секунд"
                )

                return [
                    {"currency": currency, "rate": rate}
                    for currency, rate in rates.items()
                ]
        else:
            error_info = data.get("error", {})
            logger.error(f"❌ API вернуло ошибку: {error_info}")

    except Exception as e:
        logger.error(f"❌ Ошибка: {e}")

    return []
