# КВЕСТ 2. Читает .env (Лекция 3, слайд 12; Лекция 1, слайд 14).
# Здесь всё уже готово, ты это написал сам.

import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

BOT_TOKEN = os.getenv('BOT_TOKEN')
