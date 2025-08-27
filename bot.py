import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Базовая база знаний FAQ (пока простая)
FAQ_DATABASE = [
    {
        "id": 1,
        "question": "Как оформить заказ?",
        "keywords": ["заказ", "оформить", "купить", "заказать"],
        "answer": "Для оформления заказа:\n1. Выберите товар\n2. Добавьте в корзину\n3. Заполните контактные данные\n4. Выберите способ оплаты",
        "category": "заказы"
    },
    {
        "id": 2,
        "question": "Сколько стоит доставка?",
        "keywords": ["доставка", "стоимость", "цена", "сколько", "стоит"],
        "answer": "Стоимость доставки:\n• По городу: 200 руб\n• За город: 350 руб\n• При заказе от 3000 руб - доставка бесплатно",
        "category": "доставка"
    },
    {
        "id": 3,
        "question": "Как вернуть товар?",
        "keywords": ["возврат", "вернуть", "товар", "обмен"],
        "answer": "Возврат товара возможен в течение 14 дней:\n1. Сохраните чек\n2. Товар должен быть в оригинальной упаковке\n3. Обратитесь к менеджеру для оформления возврата",
        "category": "возвраты"
    },
    {
        "id": 4,
        "question": "Какие способы оплаты?",
        "keywords": ["оплата", "платить", "способы", "карта", "наличные"],
        "answer": "Доступные способы оплаты:\n• Банковская карта\n• Наличными курьеру\n• Переводом на карту\n• Через СБП",
        "category": "оплата"
    },
    {
        "id": 5,
        "question": "Время работы магазина?",
        "keywords": ["время", "работы", "график", "часы", "открыт"],
        "answer": "Время работы:\n📅 Пн-Пт: 9:00 - 20:00\n📅 Сб-Вс: 10:00 - 18:00\n☎️ Телефон: +7 (XXX) XXX-XX-XX",
        "category": "контакты"
    }
]

class FAQBot:
    def __init__(self):
        self.faq_database = FAQ_DATABASE
    
    def simple_search(self, user_question: str) -> str:
        """Простой поиск по ключевым словам"""
        user_words = user_question.lower().split()
        
        best_match = None
        max_matches = 0
        
        for faq in self.faq_database:
            # Подсчитываем совпадения с ключевыми словами
            matches = 0
            for keyword in faq['keywords']:
                if keyword in user_question.lower():
                    matches += 1
            
            # Также проверяем совпадения отдельных слов
            word_matches = len(set(user_words) & set(faq['keywords']))
            total_matches = matches + word_matches
            
            if total_matches > max_matches:
                max_matches = total_matches
                best_match = faq
        
        if best_match and max_matches > 0:
            return best_match['answer']
        else:
            return self.get_fallback_response()
    
    def get_fallback_response(self) -> str:
        """Ответ когда ничего не найдено"""
        return ("🤖 Извините, я не нашел ответа на ваш вопрос.\n\n"
                "Попробуйте переформулировать вопрос или напишите /help для списка популярных вопросов.\n\n"
                "📞 Для связи с оператором: +7 (XXX) XXX-XX-XX")

# Создаем экземпляр бота
faq_bot = FAQBot()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /start"""
    welcome_message = (
        "👋 Добро пожаловать!\n\n"
        "Я помогу найти ответы на ваши вопросы.\n"
        "Просто напишите свой вопрос, и я постараюсь помочь!\n\n"
        "Например:\n"
        "• Как оформить заказ?\n"
        "• Сколько стоит доставка?\n"
        "• Как вернуть товар?\n\n"
        "Используйте /help для списка команд."
    )
    await update.message.reply_text(welcome_message)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /help"""
    help_text = (
        "🔍 **Популярные вопросы:**\n\n"
        "• Как оформить заказ?\n"
        "• Сколько стоит доставка?\n"
        "• Как вернуть товар?\n"
        "• Какие способы оплаты?\n"
        "• Время работы магазина?\n\n"
        "💬 Просто напишите ваш вопрос, и я найду ответ!\n\n"
        "**Команды:**\n"
        "/start - Начать работу\n"
        "/help - Список вопросов\n"
        "/contact - Контактная информация"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

async def contact_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик команды /contact"""
    contact_text = (
        "📞 **Контактная информация:**\n\n"
        "☎️ Телефон: +7 (XXX) XXX-XX-XX\n"
        "📧 Email: info@example.com\n"
        "🌐 Сайт: www.example.com\n\n"
        "📍 Адрес: г. Астана, ул. Примерная, 123\n\n"
        "🕒 Время работы:\n"
        "Пн-Пт: 9:00 - 20:00\n"
        "Сб-Вс: 10:00 - 18:00"
    )
    await update.message.reply_text(contact_text, parse_mode='Markdown')

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик всех текстовых сообщений"""
    user_message = update.message.text
    user_name = update.effective_user.first_name
    
    # Логируем вопрос пользователя
    logger.info(f"Пользователь {user_name} спросил: {user_message}")
    
    # Показываем что бот "думает"
    await update.message.reply_chat_action("typing")
    
    # Ищем ответ в базе знаний
    response = faq_bot.simple_search(user_message)
    
    # Отправляем ответ
    await update.message.reply_text(response)

async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Обработчик ошибок"""
    logger.error(f"Ошибка: {context.error}")
    if update.message:
        await update.message.reply_text("🔧 Произошла ошибка. Попробуйте позже.")

def main():
    """Основная функция запуска бота"""
    # Вставьте сюда токен вашего бота
    TOKEN = "8384324909:AAHuMW6se444PSRUhnsOKADQiPZCYd7dRa0"
    
    # Создаем приложение
    application = Application.builder().token(TOKEN).build()
    
    # Добавляем обработчики команд
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("contact", contact_command))
    
    # Обработчик всех текстовых сообщений
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    # Обработчик ошибок
    application.add_error_handler(error_handler)
    
    # Запускаем бота
    print("🚀 Бот запущен!")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()