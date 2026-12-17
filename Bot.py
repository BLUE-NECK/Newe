
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters
from groq import Groq

# Add your NEW tokens here
BOT_TOKEN = "9106205455:AAFETZFSVqfboDVDzarcjEA4OeP5aXrbnWE"
GROQ_API_KEY = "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"

ai = Groq(api_key=GROQ_API_KEY)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello! 🤖 I am your Groq AI bot. Send me anything!"
    )

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        response = ai.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": update.message.text}
            ]
        )

        answer = response.choices[0].message.content

        for i in range(0, len(answer), 4000):
            await update.message.reply_text(answer[i:i+4000])

    except Exception as e:
        print("Error:", e)
        await update.message.reply_text("AI error. Try again!")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("Bot is running...")
app.run_polling()
