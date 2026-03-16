from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, PreCheckoutQueryHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8603143522:AAGbuyRVCXsENtOdCOHPo7VGa1mzKu7kOsE"

PROJECTS = [
    {"name": "🎨 Portfolio", "file": "portfolio.html"},
    {"name": "🔐 Login", "file": "login.html"},
    {"name": "🌐 Website", "file": "website.html"},
    {"name": "🤖 XyrekhAi", "file": "xyrekhai.html"},
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🗂 Проекты", callback_data="projects")],
        [InlineKeyboardButton("⭐️ Донат", callback_data="donate")],
        [InlineKeyboardButton("👨‍💻 Разработчик", url="https://t.me/xyrekh")],
    ]
    await update.message.reply_text("👋 Привет! Выбери раздел:", reply_markup=InlineKeyboardMarkup(keyboard))

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "projects":
        keyboard = [[InlineKeyboardButton(f"{p['name']}", callback_data=f"file_{i}")] for i, p in enumerate(PROJECTS)]
        keyboard.append([InlineKeyboardButton("🔙 Назад", callback_data="back")])
        await query.edit_message_text("📂 Мои проекты:", reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data.startswith("file_"):
        index = int(query.data.split("_")[1])
        project = PROJECTS[index]
        await query.message.reply_text(f"📤 Отправляю: {project['name']}...")
        with open(project["file"], "rb") as f:
            await query.message.reply_document(document=f, filename=project["file"])

    elif query.data == "donate":
        await context.bot.send_invoice(
            chat_id=query.message.chat_id,
            title="⭐️ Донат",
            description="Поддержи разработчика звёздами Telegram!",
            payload="donate_stars",
            currency="XTR",
            prices=[{"label": "Донат", "amount": 50}],
        )

    elif query.data == "back":
        keyboard = [
            [InlineKeyboardButton("🗂 Проекты", callback_data="projects")],
            [InlineKeyboardButton("⭐️ Донат", callback_data="donate")],
            [InlineKeyboardButton("👨‍💻 Разработчик", url="https://t.me/xyrekh")],
        ]
        await query.edit_message_text("👋 Привет! Выбери раздел:", reply_markup=InlineKeyboardMarkup(keyboard))

async def pre_checkout(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.pre_checkout_query.answer(ok=True)

async def successful_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🙏 Спасибо за донат! Ты лучший ⭐️")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button_handler))
app.add_handler(PreCheckoutQueryHandler(pre_checkout))
app.add_handler(MessageHandler(filters.SUCCESSFUL_PAYMENT, successful_payment))
app.run_polling()
