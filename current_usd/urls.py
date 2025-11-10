from django.urls import path

from .views import get_current_usd

urlpatterns = [
    path("get-current-usd/", get_current_usd, name="get_currrent_usd"),
]
