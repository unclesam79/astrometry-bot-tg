import os

from dotenv import load_dotenv
from telegram import ForceReply, Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

import astrometry

# Define a few command handlers. These usually take the two arguments update and
# context.
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /start is issued."""
    user = update.effective_user
    await update.message.reply_html(
        rf"Hi {user.mention_html()}!",
        reply_markup=ForceReply(selective=True),
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Send a message when the command /help is issued."""
    await update.message.reply_text("Help!")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Echo the user message."""
    await update.message.reply_text(f"{update} + {update.message} + {update.message.text}")

async def process(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Perform astrometry on the user image and reply with annotated image."""
    user_image = update.message.photo[-1]
    new_file = await user_image.get_file()
    await new_file.download_to_drive(f"/app/input/{user_image.file_id}.png")
    processing_message = await update.message.reply_text("Processing... please stand by.")
    output_file_name = astrometry.process(user_image.file_id)
    with open(output_file_name, "rb") as f:
        await update.message.reply_photo(photo=f, reply_to_message_id=update.message.id, show_caption_above_media=True, caption="yooo astrometrieide it for u bro and I found the sisters obviously")
        await processing_message.delete()
    # now delete the output images

def main() -> None:
    """Start the bot."""
    # Create the Application and pass it your bot's token.
    load_dotenv()
    application = Application.builder().token(os.environ['TG_BOT_TOKEN']).build()

    # on different commands - answer in Telegram
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))

    # on image
    application.add_handler(MessageHandler(filters.PHOTO, process))

    # Run the bot until the user presses Ctrl-C
    application.run_polling(allowed_updates=Update.ALL_TYPES)

main()
