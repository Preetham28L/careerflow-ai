from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = " "

# Start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚀 CareerFlow AI Bot Started!"
    )

# Reply to messages
async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    await update.message.reply_text(
        f"You said: {user_message}"
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text.lower()

    if "job" in user_message:
        response = "🔍 Searching for jobs..."

    elif "hello" in user_message:
        response = "👋 Hello! I am CareerFlow AI."

    elif "skills" in user_message:
        response = "📚 Recommended skills: Python, SQL, Power BI"

    else:
        response = "🤖 Message received."

    await update.message.reply_text(response)

# Main app
app = ApplicationBuilder().token(TOKEN).build()

# Handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, reply))

print("Bot running...")

# Run bot
app.run_polling()