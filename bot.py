from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, CallbackQueryHandler
from telegram.error import BadRequest

# Your Bot Token
BOT_TOKEN = '8329998849:AAG3WYRGLzX7KsXZFSQRjtuUH0IpphaKdZA'

# Updated Channels and group invite links
CHANNEL_1 = "https://t.me/+ZWmZw-q1DEszMWY9"
CHANNEL_2 = "https://t.me/+2xC0erqwNuM0Njg1"
GROUP = "https://t.me/wp_marketin"

# Channel and group IDs/usernames for membership checking
CHANNEL_1_USERNAME = -1002060417316    # <-- Change to the correct new ID!
CHANNEL_2_USERNAME = -1002807612839    # <-- Change to the correct new ID!
GROUP_USERNAME = "@wp_marketin"

REACTION_BOTS = [
    "@Rxn778bot", "@Rxnprogrammer7bot", "@Rxnn769bot", "@Rxnjod8bot", "@Reaxn78bot",
    "@Aspsrrxnbot", "@Rxniconbot", "@Rxnhub78bot", "@Rxn908bot", "@Maxrax7bot",
    "@Jobrxnbot", "@Rxnk98bot", "@Jodroxrxnbot", "@Roxrxnbot", "@Redrxn7bot",
    "@Botrxnnbot", "@Rxnrootbot", "@Zoxroxnbot", "@Rootxybot", "@Rainrxnbot",
    "@Rxntimesbot", "@Runrxntimebot", "@Rexnseekerbot", "@Romrxnbot", "@Rocketrxnbot",
    "@Runrxn76bot", "@Rockrxnbot"
]

def join_keyboard():
    keyboard = [
        [InlineKeyboardButton("Join Channel 1", url=CHANNEL_1)],
        [InlineKeyboardButton("Join Channel 2", url=CHANNEL_2)],
        [InlineKeyboardButton("Join Group", url=GROUP)],
        [InlineKeyboardButton("/check (I have joined)", callback_data="check_joined")]
    ]
    return InlineKeyboardMarkup(keyboard)

async def check_membership(user_id, bot):
    async def is_member(chat):
        try:
            member = await bot.get_chat_member(chat, user_id)
            return member.status in ['member', 'creator', 'administrator']
        except BadRequest:
            return False

    ch1 = await is_member(CHANNEL_1_USERNAME)
    ch2 = await is_member(CHANNEL_2_USERNAME)
    grp = await is_member(GROUP_USERNAME)
    return ch1 and ch2 and grp

async def send_reactions(update: Update, context: ContextTypes.DEFAULT_TYPE):
    reaction_text = """Here are your 25 auto reaction bot IDs:

@Rxn778bot
@Rxnprogrammer7bot
@Rxnn769bot
@Rxnjod8bot
@Reaxn78bot
@Aspsrrxnbot
@Rxniconbot
@Rxnhub78bot
@Rxn908bot
@Maxrax7bot
@Jobrxnbot
@Rxnk98bot
@Jodroxrxnbot
@Roxrxnbot
@Redrxn7bot
@Botrxnnbot
@Rxnrootbot
@Zoxroxnbot
@Rootxybot
@Rainrxnbot
@Rxntimesbot
@Runrxntimebot
@Rexnseekerbot
@Romrxnbot
@Rocketrxnbot
@Runrxn76bot
@Rockrxnbot
"""
    await update.effective_message.reply_text(reaction_text)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    bot = context.bot

    joined = await check_membership(user_id, bot)
    if not joined:
        await update.message.reply_text(
            """Please join all the required channels and group before using the bot.

After joining, click the /check (I have joined) button below.""",
            reply_markup=join_keyboard()
        )
    else:
        await send_reactions(update, context)

async def check_join(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    bot = context.bot

    joined = await check_membership(user_id, bot)
    if not joined:
        await update.effective_message.reply_text(
            """You haven't joined all required channels/group yet. Please join them.

After joining, click the /check (I have joined) button below.""",
            reply_markup=join_keyboard()
        )
    else:
        await update.effective_message.reply_text("Thank you for joining! Here is the list of auto reaction bot IDs:")
        await send_reactions(update, context)

async def callback_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if query.data == "check_joined":
        await check_join(update, context)
        await query.answer()

if __name__ == '__main__':
    application = ApplicationBuilder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("check", check_join))
    application.add_handler(CallbackQueryHandler(callback_query_handler))

    print("Bot started...")
    application.run_polling()