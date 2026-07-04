import os
import random
import aiohttp
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

# The bot's sarcastic personality
SARCASTIC_REPLIES = [
    "Oh wow, brilliant observation!",
    "Really? That's what you're going with?",
    "I'm amazed you managed to type that.",
    "Hold on, let me call the press about this groundbreaking message.",
    "If I had a rupee for every time I heard that... actually, I'd rather have chai.",
    "Are you trying to test my patience or my coding?",
    "That makes about as much sense as a traffic jam in Bangalore.",
    "Congrats, you just wasted 5 seconds of my digital life.",
    "I'd roll my eyes but... oh wait, I don't have any.",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Ah, another human. I'm Forge. I'm sarcastic, slightly useful, and heavily caffeinated (digitally).\n\n"
        "🔹 /joke - Get a random joke (don't laugh too hard)\n"
        "🔹 /dice - Roll a dice, make decisions like an adult\n"
        "🔹 /calc 2+2 - Do basic math (I won't judge... much)\n"
        "🔹 /help - See this again\n\n"
        "Or just type anything. I'll roast you. It's what I do."
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Alright, listen up, once more:\n"
        "/joke - For a laugh\n"
        "/dice - For luck\n"
        "/calc [expression] - For your homework\n\n"
        "Or just type anything. I'll roast you. Good luck."
    )

async def dice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = random.randint(1, 6)
    await update.message.reply_text(f"🎲 It's a... {number}. Don't blame me if it's bad luck.")

async def calc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Get the math expression after the command
    text = update.message.text.replace('/calc', '').strip()
    if not text:
        await update.message.reply_text("Math needs numbers, genius. Try /calc 2+2")
        return
    try:
        # Basic safety check so no one hacks you
        if any(char in text for char in ['__', 'import', 'os', 'system']):
            await update.message.reply_text("Nice try, hacker. Stick to math.")
            return
        result = eval(text)
        await update.message.reply_text(f"Even I can do this. The answer is {result}.")
    except:
        await update.message.reply_text("Invalid math. Are you sure you passed school?")

async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get('https://official-joke-api.appspot.com/random_joke') as response:
                data = await response.json()
                joke_text = f"🤣 {data['setup']}\n... {data['punchline']}"
                await update.message.reply_text(f"Here's a joke. Don't quit your day job.\n\n{joke_text}")
    except:
        await update.message.reply_text("Joke API is down. Looks like even the internet can't handle your presence today.")

# This catches any normal text message and replies with sarcasm
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    if user_text:
        reply = random.choice(SARCASTIC_REPLIES)
        if len(user_text) > 20:
            reply = f"Wow, a whole essay. {reply}"
        await update.message.reply_text(reply)

def main():
    app = ApplicationBuilder().token(TOKEN).build()
    
    # Command handlers
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('help', help_cmd))
    app.add_handler(CommandHandler('joke', joke))
    app.add_handler(CommandHandler('dice', dice))
    app.add_handler(CommandHandler('calc', calc))
    
    # Catch-all for normal messages (sarcastic replies)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("🔥 Sarcastic Bot is running... Try not to annoy it.")
    app.run_polling()

if __name__ == "__main__":
    main()