from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8454944291:AAFSGkZ8jGdaKFrAE3lUBm4Ga0nQDguHf94"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [InlineKeyboardButton("🎁 Open Your Gift", url="https://t.me/PenguinBirthdaySpecial")]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    caption = """
˚₊· ͟͟͞͞➳❥ 𝐇𝐚𝐩𝐩𝐲 𝐁𝐢𝐫𝐭𝐡𝐝𝐚𝐲 🎂❤️

Aaj ka din bohot special hai,  
kyuki aaj ek bohot special insaan ka birthday hai ✨

Hum dono ki taraf se tumhe  
dher saari wishes, happiness aur smiles 🎀

Tum hamesha aise hi khush raho,  
hasta raho aur apni life me bohot aage badho 🌹

Aaj humne tumhare liye  
ek chhota sa special gift tayyar kiya hai 🎁❤️

Neeche click karke apna gift open karo ✨
"""

    with open("birthday.jpg", "rb") as photo:
        await update.message.reply_photo(
            photo=photo,
            caption=caption,
            reply_markup=reply_markup
        )

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))

print("Bot is running...")
app.run_polling()