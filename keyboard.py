from telegram import KeyboardButton, ReplyKeyboardMarkup

def main_menu():
    keyboard = [
        [KeyboardButton("kino turlari")],
        [KeyboardButton("random kino turlari")],
        [KeyboardButton("telegram bot haqida")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

def kino_turlari_menusi():
    keyboard = [
        [KeyboardButton("comedy")],
        [KeyboardButton("drama")],
        [KeyboardButton("action")],
        [KeyboardButton("Ortga")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
