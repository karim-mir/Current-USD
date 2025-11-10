from django.http import JsonResponse

from .models import CurrencyRate
from .services import get_currency_rates


def get_current_usd(request):
    """
    Возвращает актуальный курс USD/RUB и 10 последних запросов в формате JSON.
    """
    # Получаем актуальный курс (функция сама проверит кеш)
    get_currency_rates()

    # Получаем 10 последних сохраненных записей из БД
    last_rates = CurrencyRate.objects.filter(currency="RUB")[:10]

    # Формируем ответ
    response_data = {
        "current_rate": str(last_rates[0].rate) if last_rates else None,
        "last_10_requests": [
            {
                "id": rate.id,
                "rate": str(rate.rate),
                "date_added": rate.date_added.isoformat(),
            }
            for rate in last_rates
        ],
    }

    return JsonResponse(response_data)
