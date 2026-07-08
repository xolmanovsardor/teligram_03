from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
from keyboard import main_menu, kino_turlari_menusi
import config
import data

updater = Updater(config.TOKEN, use_context=True)
dp = updater.dispatcher

def start(update, context):
    update.message.reply_text(
        "salom xush kelibsiz \n botdan foydalanish uchun menyudan birini tanlang", 
        reply_markup=main_menu()
    )

def help_command(update, context):
    update.message.reply_text("help buyrug'i ishladi, sizga yordam berish uchun shu yerdaman")

def kino_turlari_handler(update, context):
    update.message.reply_text("Kino turlaridan birini tanlang:", reply_markup=kino_turlari_menusi())

def handle_genre_selection(update, context):
    genre = update.message.text.lower()
    chat_id = update.message.chat_id
    
    waiting = update.message.reply_text(f"🔄 Kinogo saytidan {genre} yuklanmoqda...")
    movies = data.get_kinogo_movies(genre)
    context.bot.delete_message(chat_id=chat_id, message_id=waiting.message_id)
    
    if not movies:
        update.message.reply_text("⚠️ Kinolarni yuklashda xatolik bo'ldi.", reply_markup=kino_turlari_menusi())
        return

    for movie in movies:
        caption_text = f"🎬 {movie['title']}\n\nℹ️ {movie['info']}"
        try:
            context.bot.send_photo(chat_id=chat_id, photo=movie['img'], caption=caption_text[:1024])
        except:
            update.message.reply_text(caption_text[:4096])
            
    update.message.reply_text("🍿 10 ta yangi kino yuklandi! Yana bossangiz, boshqalari chiqadi.", reply_markup=kino_turlari_menusi())

def random_kino_handler(update, context):
    update.message.reply_text("tez orada bu bo'limni ishga tushiramiz", reply_markup=main_menu())

def bot_haqida_handler(update, context):
    update.message.reply_text(data.ABOUT_TEXT, reply_markup=main_menu())

def ortga_handler(update, context):
    update.message.reply_text("Asosiy menyu", reply_markup=main_menu())


dp.add_handler(CommandHandler("start", start))
dp.add_handler(CommandHandler("help", help_command))

dp.add_handler(MessageHandler(Filters.text("kino turlari"), kino_turlari_handler))
dp.add_handler(MessageHandler(Filters.text("random kino turlari"), random_kino_handler))
dp.add_handler(MessageHandler(Filters.text("telegram bot haqida"), bot_haqida_handler))

dp.add_handler(MessageHandler(Filters.text("comedy"), handle_genre_selection))
dp.add_handler(MessageHandler(Filters.text("drama"), handle_genre_selection))
dp.add_handler(MessageHandler(Filters.text("action"), handle_genre_selection))
dp.add_handler(MessageHandler(Filters.text("Ortga"), ortga_handler))

updater.start_polling()
updater.idle()
