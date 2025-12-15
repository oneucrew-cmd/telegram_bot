from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

PHOTOS = [
    "photos/1.jpg",
    "photos/2.jpg"
]

user_index = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    idx = user_index.get(user_id, 0)

    with open(PHOTOS[idx], "rb") as photo:
        await context.bot.send_photo(
            chat_id=update.effective_chat.id,
            photo=photo
        )

    user_index[user_id] = (idx + 1) % len(PHOTOS)

app = ApplicationBuilder().token("8349504972:AAFPZhbHGCfsDWY53rUq3mNb4X2zc7Xk67w").build()
app.add_handler(CommandHandler("start", start))

if __name__ == '__main__':
    app.run_polling()
