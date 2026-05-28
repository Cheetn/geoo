from telegram import Update, KeyboardButton, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes
from PIL import Image
import random, os

from components.supabase_handler import get_all_locs, upload_locs, upload_image

PHOTO_DIR = "./temp"
os.makedirs(PHOTO_DIR, exist_ok=True)

tracker_dict = {}
user_state = {}


# Start command
# async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
#     await update.message.reply_text("Hi! Send me a photo and I’ll ask for your location.")

# When photo is received
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not user_state.get(user_id):
        return
    if not update.message.photo:

        chat_id = update.effective_chat.id

        if not update.message or not update.message.photo:
            await context.bot.send_message(
                chat_id=chat_id,
                text="❌ Please send a valid photo."
            )
        return

    # Get the highest resolution photo
    photo = update.message.photo[-1]
    file = await context.bot.get_file(photo.file_id)

    user = update.effective_user


    # Define a unique filename
    cur_names = get_all_locs()
    print(cur_names)
    name = None
    while not name:
        name = str(random.randrange(1000,10000))
        if name not in cur_names:
            print(name)

    tracker_dict[user_id] = [name, (None, None)]

    filename = f"{name}.jpg"
    file_path = os.path.join(PHOTO_DIR, filename)

    # Download photo to disk
    await file.download_to_drive(file_path)

    # Resize to 500x500 (ignore aspect ratio)
    with Image.open(file_path) as img:
        img_resized = img.resize((500, 500))
        img_resized.save(file_path)


    # Send keyboard to request location
    location_button = KeyboardButton("Send Location", request_location=True)
    #reply_markup = ReplyKeyboardMarkup([[location_button]], resize_keyboard=True, one_time_keyboard=True)

    chat_id = update.effective_chat.id

    await context.bot.send_message(
        chat_id=chat_id,
        #reply_markup=reply_markup,
        text="📸 Photo received, please share your location so we can process it accurately."
        
    )

# When location is received
async def handle_location(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not user_state.get(user_id):
        return
    if user_id not in tracker_dict:
        return
    latitude = update.message.location.latitude
    longitude = update.message.location.longitude

    user = update.effective_user


    tracker_dict[user_id] = [tracker_dict[user_id][0], (latitude, longitude)]

    res = upload_locs(tracker_dict[user_id][0], latitude, longitude)
    upload_image(tracker_dict[user_id][0]+".jpg")
    print(res)

    chat_id = update.effective_chat.id

    await context.bot.send_message(
        chat_id=chat_id,
        text="📍 Got your location!\n🖼️ Your image is being reviewed 👀"
    )
    user_state[user_id] = False
    
# Run the bot
async def start_telegram_bot(bot_token: str):
    app = ApplicationBuilder().token(bot_token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo))
    app.add_handler(MessageHandler(filters.LOCATION, handle_location))

    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    return app

#start the bot
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    user = update.effective_user
    username = user.username if user.username else user.first_name

    # activate user session
    user_state[user_id] = True

    await update.message.reply_text(
        f"✅ Bot activated!\nWelcome {username}\nNow you can send a photo."
    )