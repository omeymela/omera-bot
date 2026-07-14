import os
import requests
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# YOUR TOKENS
TELEGRAM_TOKEN = "8194043291:AAFCRn0Sic5oFnOZ6Z4lGLtr_VeiWzbpoYQ"
TMDB_API_KEY = "268bae5eaeb860c503224cc42e360ac9"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # If user came from channel button
    if context.args and context.args[0] == "houseofdragon":
        await houseofdragon_command(update, context)
        return
    
    # Show join channels immediately
    await houseofdragon_command(update, context)

async def check_membership(update: Update, context: ContextTypes.DEFAULT_TYPE, channel_username: str):
    user_id = update.effective_user.id
    try:
        member = await context.bot.get_chat_member(chat_id=channel_username, user_id=user_id)
        if member.status in ['member', 'administrator', 'creator']:
            return True
        return False
    except:
        return False

async def houseofdragon_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    CHANNEL_1 = "@house_of_the_dragonsss"
    CHANNEL_2 = "@maylaar"
    
    in_1 = await check_membership(update, context, CHANNEL_1)
    in_2 = await check_membership(update, context, CHANNEL_2)
    
    if not in_1 or not in_2:
        message = "Hello! You Need to Join My Channels To Use Me. Kindly Join Both Channels\n\n"
        
        keyboard = [
            [InlineKeyboardButton("🔹 Join Channel 1", url="https://t.me/house_of_the_dragonsss")],
            [InlineKeyboardButton("🔹 Join Channel 2", url="https://t.me/maylaar")],
            [InlineKeyboardButton("✅ Try Again", callback_data="check_again")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.message.reply_text(message, reply_markup=reply_markup)
        return
    
    await update.message.reply_text(
        f"🎬 *DOWNLOAD HOUSE OF THE DRAGON HERE*\n\n"
        f"Click the button below to access the channel:\n\n"
        f"🔥 Enjoy!",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("📥 Download House of the Dragon", url="https://t.me/+L0Ipdu6XMt9jMWZk")]
        ])
    )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    try:
        await query.answer()
    except:
        pass
    
    data = query.data
    
    if data == "check_again":
        CHANNEL_1 = "@house_of_the_dragonsss"
        CHANNEL_2 = "@maylaar"
        
        in_1 = await check_membership(update, context, CHANNEL_1)
        in_2 = await check_membership(update, context, CHANNEL_2)
        
        if in_1 and in_2:
            await query.message.edit_text(
                f"🎬 *DOWNLOAD HOUSE OF THE DRAGON HERE*\n\n"
                f"Click the button below to access the channel:\n\n"
                f"🔥 Enjoy!",
                parse_mode="Markdown",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("📥 Download House of the Dragon", url="https://t.me/+L0Ipdu6XMt9jMWZk")]
                ])
            )
        else:
            message = "🚫 *Still locked!*\n\nYou haven't joined both channels yet.\n\n"
            if not in_1:
                message += f"🔹 Join: @house_of_the_dragonsss\n"
            if not in_2:
                message += f"🔹 Join: @maylaar\n"
            message += "\n*Join both and click Try Again!*"
            
            keyboard = [[InlineKeyboardButton("✅ Try Again", callback_data="check_again")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await query.message.edit_text(message, parse_mode="Markdown", reply_markup=reply_markup)

def main():
    print("🤖 Starting Movie Bot...")
    print("✅ Bot is running! Press Ctrl+C to stop.")
    
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("houseofdragon", houseofdragon_command))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    application.run_polling()

if __name__ == "__main__":
    main()