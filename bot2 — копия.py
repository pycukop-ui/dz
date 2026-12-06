from token1 import token
import telebot
bot = telebot.TeleBot(token)
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. И я расскажу как долго разлогается пластик.Для этого используйте команду /plastic !")

@bot.message_handler(commands=['plastic'])
def send_plastic(message):
    bot.reply_to(message, "Привет! Вот примеры:")
    bot.reply_to(message, 'Одежда и обувь: 1-50 лет')
    bot.reply_to(message, 'Картон: 2-6 месяцев')
    bot.reply_to(message, 'Железные банки: 10 лет')
    bot.reply_to(message, 'Стекло: 1000 лет')
    bot.reply_to(message, 'Батарейка: 100 лет')
    bot.reply_to(message, 'Загрязнение почвы приводит к разным экологическим проблемам!')
    bot.reply_to(message, 'Не выкидывайте мусор, а сортируйте его! Не сжигайте его, а перерабатывайте мусор!')
@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")


#@bot.message_handler(func=lambda message: True)
#def echo_all(message):
    #bot.reply_to(message, message.text)

bot.polling()