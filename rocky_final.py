import telebot

# আপনার নতুন ও সচল টোকেন
TOKEN = "8634321172:AAE9JuVeH0Lv6xRx_MflwEYGpt5SmP--rQI"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "জি রকি ভাই! এবার আপনার বোট একদম সচল। মিশন সাকসেস!")

print("বোট চালু হয়েছে... টেলিগ্রামে চেক করুন।")
bot.polling()
