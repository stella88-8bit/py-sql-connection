# КВЕСТ 1.
# TODO: добавь ADMIN_ID. В .env всё хранится текстом, а id нужен числом (ТЗ, раздел 10).

import os

from dotenv import load_dotenv


load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
DATABASE_URL = os.getenv('DATABASE_URL')
