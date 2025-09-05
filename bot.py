from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Вставьте свои данные
TOKEN = "8247175454:AAExI-EYKpCqk0aWXe04Mgw_ixDJjnily-E"   # токен от BotFather
ADMIN_ID = 850847041     # ваш Telegram ID

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Введите данные клиента, которому нужна помощь в банкротстве.")

# Обработка сообщений
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    # отправка вам
    msg = (
        f"📩 Новые данные:\n\n"
        f"👤 Имя: {user.first_name} {user.last_name or ''}\n"
        f"🔗 Username: @{user.username or 'нет'}\n"
        f"🆔 ID: {user.id}\n\n"
        f"📝 Сообщение: {text}"
    )
    await context.bot.send_message(chat_id=ADMIN_ID, text=msg)

    # ответ пользователю
    await update.message.reply_text("Спасибо! Ваши данные отправлены.")

# Запуск
def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()

if __name__ == "__main__":
    main()
