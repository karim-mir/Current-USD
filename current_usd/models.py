from django.db import models


class CurrencyRate(models.Model):
    currency = models.CharField(max_length=3, verbose_name="Валюта")
    rate = models.DecimalField(
        max_digits=10, decimal_places=4, verbose_name=" Курс к USD"
    )
    date_added = models.DateTimeField(
        auto_now_add=True, verbose_name="Дата и время запроса"
    )

    def __str__(self):
        return f"1 USD = {self.rate} {self.currency}"

    class Meta:
        ordering = ["-date_added"]  # Сортировка по убыванию даты (сначала новые)
        verbose_name = "Курс валюты"
        verbose_name_plural = "Курсы валюты"
