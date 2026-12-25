# Этот файл уже готов, менять ничего не нужно.
# Он читает секреты из .env, чтобы токен и пароль не лежали в коде.
import os

from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv('DATABASE_URL')

BOT_TOKEN = os.getenv('BOT_TOKEN')
