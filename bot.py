from config import token
import telebot
import time, threading, schedule, random
import os

#from bot_logic import gen_pass
# Подключение к боту
bot = telebot.TeleBot(token)


#@bot.message_handler(commands=['start', 'help'])
#def start(message):
    #bot.reply_to(message, 'Привет, я твой бот!')

@bot.chat_join_request_handler()
def make_some(message: telebot.types.ChatJoinRequest):
    bot.send_message(message.chat.id, 'I accepted a new user!')
    bot.approve_chat_join_request(message.chat.id, message.from_user.id)

@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Используйте команду /set для устоновки таймера")


def beep(chat_id) -> None:
    """Send the beep message."""
    bot.send_message(chat_id, text='Beep!')


@bot.message_handler(commands=['set'])
def set_timer(message):
    args = message.text.split()
    if len(args) > 1 and args[1].isdigit():
        sec = int(args[1])
        schedule.every(sec).seconds.do(beep, message.chat.id).tag(message.chat.id)
    else:
        bot.reply_to(message, 'Usage: /set <seconds>')


@bot.message_handler(commands=['unset'])
def unset_timer(message):
    schedule.clear(message.chat.id)

#картинки

@bot.message_handler(commands=['mem'])
def send_mem(message):
    img_name = random.choice(f)
    with open(f'images/{img_name}', 'rb') as f:  
        bot.send_photo(message.chat.id, f)  
    
    #with open('images/w1.webp', 'rb') as f:  
        #bot.send_photo(message.chat.id, f)  

bot.infinity_polling(allowed_updates=telebot.util.update_types)
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text.lower() == 'привет':
        bot.reply_to(message, 'Привет, как дела?')
    else:
        bot.send_message(message.chat.id, message.text)
@bot.message_handler(content_types=['new_chat_members'])
def make_some(message):
    bot.send_message(message.chat.id, 'I accepted a new user!')
    bot.approve_chat_join_request(message.chat.id, message.from_user.id)
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text) 
#Запуск бота (Команда всегдаа должна быть в конце)
if __name__ == '__main__':
    threading.Thread(target=bot.infinity_polling, name='bot_infinity_polling', daemon=True).start()
    while True:
        schedule.run_pending()
        time.sleep(1)
