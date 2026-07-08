#from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
#from telegram import KeyboardButton , ReplyKeyboardMarkup
#from keyboard import main_menu, kino_turlari_menusi
#import config

#update = Updater(config.TOKEN , use_context=True)

#dp = update.dispatcher


#def kino_turlari_handler(update, context):
#        "Kino turlaridan birini tanlang:", 
 #       reply_markup=kino_turlari_menusi()  
#    )




#def start(update, context):
#    update.message.reply_text("salom xush kelibsiz \n botdan foydalanish uchun menyudan birini tanlang", reply_markup=main_menu())

#dp.add_handler(CommandHandler("start", start))

#def comedy_handler(update, context):
#    update.message.reply_text(
#        "komediya kinolari: \n1. The Hangover \n2. Superbad \n3. Step Brothers \n4. Bridesmaids \n5. Anchorman: The Legend of Ron Burgundy \n6. The 40-Year-Old Virgin \n7. Tropic Thunder \n8. Zoolander \n9. Shaun of the Dead \n10. Ferris Bueller's Day Off", reply_markup=main_menu()
#    )
    
#dp.add_handler(MessageHandler(Filters.text("comedy"), comedy_handler))

#def texnik_ishlar_handler(update, context):
 #   update.message.reply_text("Texnik ishlar ketayapti, \n tez orada bu bo'limni ishga tushiramiz")
#
#dp.add_handler(MessageHandler(Filters.text("drama"), texnik_ishlar_handler))

#dp.add_handler(MessageHandler(Filters.text("action"), texnik_ishlar_handler))


#def random_kino_handler(update, context):
#    update.message.reply_text("tez orada bu bo'limni ishga tushiramiz")

#dp.add_handler(MessageHandler(Filters.text("random kino turlari"), random_kino_handler))

#def bot_haqida_handler(update, context):
#    update.message.reply_text(
#        "bu bot kino turlari haqida ma'lumot berish uchun ishlatiladi, \n bu bot egasi:Xolmanov Sardor \n batafsil ma'lumot uchun @sardor_xolmanov ga murojaat qiling"
#    )
    
#dp.add_handler(MessageHandler(Filters.text("telegram bot haqida"), bot_haqida_handler))

#def ortga_handler(update, context):
#    update.message.reply_text("Asosiy menyu", reply_markup=main_menu())

#dp.add_handler(MessageHandler(Filters.text("Ortga"), ortga_handler))

#def random_kino_handler(update, context):
#    update.message.reply_text("tez orada bu bo'limni ishga tushiramiz")


#def bot_haqida_handler(update, context):
#    update.message.reply_text(
#        "bu bot kino turlari haqida ma'lumot berish uchun ishlatiladi, \n bu bot egasi:Xolmanov Sardor \n batafsil ma'lumot uchun @sardor_xolmanov ga murojaat qiling"
#    )



#def help(update, context):
#    update.message.reply_text("help buyrug'i ishladi,sizga yordam berish uchun shu yerdaman")

#dp.add_handler(CommandHandler("help", help))
#
#dp.add_handler(MessageHandler(Filters.text("kino turlari"), kino_turlari_handler))



#update.start_polling()

#update.idle()