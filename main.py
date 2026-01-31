from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, ContextTypes, filters

TOKEN = "8483894073:AAGT4uDHPj0oBoJgUARK-zaTiHn3vuVpjOI"
ADMIN_CHAT_ID = 7493728528

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلًا 👋\nاكتب رسالتك وسيتم إرسالها.")

async def forward_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.message.from_user
    text = update.message.text

    msg = f"""
📩 رسالة جديدة:

👤 الاسم: {user.first_name}
🔹 اليوزر: @{user.username}
🆔 ID: {user.id}

💬 الرسالة:
{text}
"""
    await context.bot.send_message(chat_id=ADMIN_CHAT_ID, text=msg)
    await update.message.reply_text("تم إرسال رسالتك ✅")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_message))

print("Bot is running...")
app.run_polling()