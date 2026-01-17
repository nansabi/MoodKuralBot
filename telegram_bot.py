import telebot
import random
import os
from dotenv import load_dotenv


# ===============================
#  SET YOUR BOT TOKEN
# ===============================
load_dotenv()  # Load variables from .env

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(BOT_TOKEN) # Use the TeleBot machine from telebot library and it creates my telegram bot using this token   Build my bot using this key

# ===============================
#   KURAL DATABASE (example)
# ===============================

kural_data = {
    "love": [
        {
            "kural": "அன்பும் அறனும் உடைத்தாயின் இல்வாழ்க்கை...",
            "vilakam": "இல்வாழ்க்கை பண்புடையதாகவும் பயனுடையதாகவும்..."
        },
        {
            "kural": "அன்பிற்கும் உண்டோ அடைக்குந்தாழ்...",
            "vilakam": "அன்பைத் தாழ்ப்பாள் போட்டு அடைக்க முடியாது..."
        }
    ],

    "happy": [
        {
            "kural": "இன்பம் என்பது மனநிறைவு...",
            "vilakam": "மனநிறைவு உள்ளவர்க்கே உண்மையான இன்பம்..."
        }
    ],

    "sad": [
        {
            "kural": "துன்பத்திற்குப் பிறகு இன்பம் வரும்...",
            "vilakam": "துன்பம் தற்காலிகம்; பொறுத்தவர்கள் இன்பம் பெறுவர்..."
        }
    ]
}


# ===============================
#     BOT COMMAND HANDLERS
# ===============================

@bot.message_handler(commands=['start']) # “If someone types /start, run the below function.”
def send_welcome(message):
    bot.reply_to(
        message,
        "🌸 வணக்கம்! MoodKural Bot-க்கு வருக!\n\n"
        "உங்கள் *mood* type செய்யுங்கள்:\n"
        "`love`, `happy`, `sad`"
    )


@bot.message_handler(func=lambda m: True) # Run the function below for every message the user sends, no matter what it is.”
def send_kural(message):
    mood = message.text.lower()

    if mood not in kural_data:
        bot.reply_to(
            message,
            "❌ Mood not found!\nTry: `love`, `happy`, `sad`"
        )
        return

    # Pick random Kural from mood list
    selected = random.choice(kural_data[mood])

    kural_text = selected["kural"]
    vilakam_text = selected["vilakam"]

    reply = f"**Kural:**\n{kural_text}\n\n**Vilakam:**\n{vilakam_text}"

    bot.reply_to(message, reply, parse_mode="Markdown") # message → the full message object  about the user their message , id  [If you REMOVE parse_mode="Markdown", the bot will send text without bold or styling.]



# ===============================
#       START BOT
# ===============================

print("Bot is running...")
bot.infinity_polling()
