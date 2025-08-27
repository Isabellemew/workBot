# Telegram FAQ Bot

Этот проект — Telegram-бот для автоматического ответа на часто задаваемые вопросы (FAQ).

## Запуск

1. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
2. Укажите токен Telegram-бота в файле `bot.py`:
   ```python
   TOKEN = "ВАШ_ТОКЕН"
   ```
3. Запустите бота:
   ```bash
   python bot.py
   ```

## Структура проекта
- `bot.py` — основной код Telegram-бота
- `requirements.txt` — зависимости Python

## Для разработчиков
- Используется библиотека [`python-telegram-bot`](https://python-telegram-bot.org/)
- Логирование включено для отладки
- FAQ хранится в виде списка словарей внутри `bot.py`
- Для добавления новых вопросов — расширяйте список `FAQ_DATABASE`

## Требования
- Python 3.12+
- pip
