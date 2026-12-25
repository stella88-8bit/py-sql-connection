# КВЕСТ 11. Финальный босс: тут подсказок меньше.
# Напиши весь файл сам по образцу new_ad.py и catalog.py.
from aiogram import Router

router = Router()

# 1. Кнопка "Search" -> состояние Search.word -> "What are you looking for?"
# 2. Пришло слово -> search_ads -> "Found: N"
# 3. Если N > 0: "Results:" с клавиатурой ads_kb(ads)
# 4. Не забудь про state.clear()
