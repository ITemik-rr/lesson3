import telebot # библиотека telebot
from config import token # импорт токена
import re
bot = telebot.TeleBot(token) 

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я бот для управления чатом.")



@bot.message_handler(commands=['ban'])
def ban_user(message):
    if message.reply_to_message: #проверка на то, что эта команда была вызвана в ответ на сообщение 
        chat_id = message.chat.id # сохранение id чата
         # сохранение id и статуса пользователя, отправившего сообщение
        user_id = message.reply_to_message.from_user.id
        user_status = bot.get_chat_member(chat_id, user_id).status 
         # проверка пользователя
        if user_status == 'administrator' or user_status == 'creator':
            bot.reply_to(message, "Невозможно забанить администратора.")
        else:
            bot.ban_chat_member(chat_id, user_id) # пользователь с user_id будет забанен в чате с chat_id
            bot.reply_to(message, f"Пользователь @{message.reply_to_message.from_user.username} был забанен.")
    else:
        bot.reply_to(message, "Эта команда должна быть использована в ответ на сообщение пользователя, которого вы хотите забанить.")
@bot.message_handler(func=lambda message: True)
def check_message_for_links(message):
    # Получаем текст сообщения
    text = message.text or ''

    # Регулярное выражение для поиска URL
    url_pattern = r'https?://\S+|www\.\S+'
    if re.search(url_pattern, text):
        # Получаем информацию о пользователе
        user_id = message.from_user.id
        user_name = message.from_user.first_name

        try:
            # Баним пользователя в чате
            bot.ban_chat_member(message.chat.id, user_id)

            # Отправляем уведомление о бане
            ban_message = f"Пользователь {user_name} (ID: {user_id}) забанен за отправку ссылки."
            bot.send_message(message.chat.id, ban_message)

        except Exception as e:
            # Обрабатываем возможные ошибки (например, если бот не администратор)
            error_msg = f"Не удалось забанить пользователя {user_name}. Ошибка: {str(e)}"
            bot.send_message(message.chat.id, error_msg)
    else:
        # Если ссылки нет, можно оставить эхо‑ответ или ничего не делать
        pass
bot.infinity_polling(none_stop=True)
