import logging


class ShortFormatter(logging.Formatter):
    """Для терминала: время и суть в одну строку."""

    def format(self, record):
        mark = {"WARNING": "! ", "ERROR": "ОШИБКА: "}.get(record.levelname, "")
        text = record.getMessage().replace("\n", " ")
        if record.levelno >= logging.ERROR:
            text += "  (подробности в bot.log)"
        return f"{self.formatTime(record, '%H:%M:%S')}  {mark}{text}"


def only_important(record):
    # в терминал: свои сообщения и чужие предупреждения и ошибки
    return record.name == "root" or record.levelno >= logging.ERROR


def setup_logging():
    # в файл: всё и подробно
    file = logging.FileHandler("bot.log", encoding="utf-8")
    file.setFormatter(logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(module)s:%(lineno)d | %(message)s"
    ))

    # в терминал: коротко
    console = logging.StreamHandler()
    console.setFormatter(ShortFormatter())
    console.addFilter(only_important)

    logging.basicConfig(level=logging.INFO, handlers=[file, console])


async def log_event(handler, event, data):
    """Срабатывает на КАЖДОЕ сообщение и нажатие кнопки, до обработчика."""
    user = event.from_user
    if hasattr(event, "data"):
        what = f"[кнопка {event.data}]"
    elif event.text:
        what = event.text[:40]
    elif event.photo:
        what = "[фото]"
    else:
        what = "[другое]"
    state = data.get("raw_state")
    step = f"  (шаг {state})" if state else ""
    logging.info("%s → %s%s", user.first_name, what, step)
    # эта строка попадает только в файл
    logging.getLogger("details").info("id=%s, полный текст: %s", user.id, getattr(event, "text", None))
    return await handler(event, data)
