# БОТ COVID-19(v3)

from email import message
from covid import Covid
from telebot import apihelper
import telebot
import time
import sqlite3

# Прописываем ТОКЕН бота
token = '1626852831:AAGviqLk_sgJEV7VxEm1AFeASo-jPOXlxLg'
bot = telebot.TeleBot(token=token)
idlist = []

# Создаем клавиатуру
keyboard1 = telebot.types.ReplyKeyboardMarkup()

# Придаем значения
keyboard1.add('Portugal', 'Usa', 'Russia', 'China', 'Australia', 'Mexico', 'Germany', 'Italy', 'Kazakhstan', 'Turkey', 'Uzbekistan', 'Canada', 'Iran', 'India', 'Argentina', 'Azerbaijan')

# Добавляем инлайн кнопки
markup = telebot.types.InlineKeyboardMarkup()

# Придаем значения
markup.add(telebot.types.InlineKeyboardButton(
    text='Русский 🇷🇺', callback_data=3))
markup.add(telebot.types.InlineKeyboardButton(
    text='Azərbaycan 🇦🇿', callback_data=4))
markup.add(telebot.types.InlineKeyboardButton(
    text='English 🇬🇧', callback_data=5))

# Источник информации
covid = Covid(source="worldometers")

# Список стран
countries = covid.list_countries()

# При команде старт
@bot.message_handler(commands=['start'])
def start_message(message):
     # Отправляем стикер
    bot.send_sticker(
        message.chat.id, 'CAACAgIAAxkBAAEChnNg4DgdmeuRcdF7776l83pXm3kmYgAC_AAD9wLID-JKwmellSruIAQ')

    # Если пользователь хочет поменять язык
    if message.text == "/start":
        id = message.from_user.id
        name = message.from_user.first_name
        bot.send_message(message.chat.id, text = name + ", select a language ⤵️ ", reply_markup=markup) 

        # Устанавливаем соединение с базой данных
        connection = sqlite3.connect('my_database.db')
        cursor = connection.cursor()

        # Создаем таблицу Users
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
        id INTEGER PRIMARY KEY,
        tgID INTEGER NOT NULL,
        username TEXT NOT NULL)
        ''')

        #Проверяем нет ли пользователя в базе
        if str(id) not in(str(idlist)):
            # Добавляем нового пользователя
            cursor.execute('INSERT INTO Users (username, tgID) VALUES (?, ?)', (name,id,))

        idlist.append(str(id))
        print(idlist)

        # Сохраняем изменения и закрываем соединение
        connection.commit()
        connection.close()

# Получаем данные
@bot.callback_query_handler(func=lambda call: True)
def query_handler(call):
    # Строка уведомления
    bot.answer_callback_query(callback_query_id=call.id, text="Wait" + "\n" "Подождите" + "\n" "Gözləyin")
    answer = ''

    # Русский
    if call.data == '3':
        name = call.from_user.first_name
        time.sleep(1)
        answer = f'<b>Привет </b>' + name + f', я информатор о распространении коронавирусной инфекции. Выберите название страны.' + \
            "\n\n" f'<b>Примечание: пишите названия стран на английском языке, просьба отправлять сообщения по одному. </b>'

        c = bot.send_message(call.message.chat.id, answer, parse_mode='html',  reply_markup=keyboard1)
        bot.register_next_step_handler(c, send_textr)

        # Закрываем клавиатуру
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)

        # Удаляем сообщение
        bot.delete_message(call.message.chat.id, call.message.message_id)

    # Азербайджанский
    elif call.data == '4':
        time.sleep(1)
        name = call.from_user.first_name
        answer = f'<b>Salam </b>' + name + f', mən hər hansı bir ölkədə koronavirus məlumatları haqqında sizə məlumat verə bilərəm.' + \
            "\n\n" f'<b>Qeyd: ölkələrin adlarını ingilis dilində yazın, spam elemeyin. </b>'
        a = bot.send_message(call.message.chat.id, answer, parse_mode='html',  reply_markup=keyboard1)
        bot.register_next_step_handler(a, send_texta)

        # Закрываем клавиатуру
        bot.edit_message_reply_markup(
            call.message.chat.id, call.message.message_id)

        # Удаляем сообщение
        bot.delete_message(call.message.chat.id, call.message.message_id)

    # Англиский
    elif call.data == '5':
        time.sleep(1)
        name = call.from_user.first_name
        answer = f'<b>Hi </b>' + name + f', I can give you information about the coronavirus data in any country.' + \
            "\n\n" f'<b>Note: Write the names of the countries in English, do not spam. </b>'
        p = bot.send_message(call.message.chat.id, answer, parse_mode='html', reply_markup=keyboard1)
        bot.register_next_step_handler(p, send_texte)

        # Закрываем клавиатуру
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)

        # Удаляем сообщение
        bot.delete_message(call.message.chat.id, call.message.message_id)

# Русский
def send_textr(message):
    # Если все по плану
    try:
        # Задаем локацию через сообщение пользователя
        location = covid.get_status_by_country_name(message.text)
        answer = f"<b>Активные больные:</b> " + str(location['active']) + "\n" f"<b>Всего заболело:</b> " + str(location['confirmed']) + "\n" f"<b>Страна:</b> " + str(location['country']) + "\n" f"<b>Вылечено:</b> " + str(
        location['recovered']) + "\n" f"<b>Умерло всего:</b> " + str(location['deaths']) + "\n" f"<b>Новых зараженных:</b> " + str(location['new_cases']) + "\n" f"<b>Новых смертей:</b> " + str(location['new_deaths']) + "\n" f"<b>Кол-во тестов:</b> " + str(location['total_tests'])
        c = bot.reply_to(message, answer, parse_mode='html')
        bot.register_next_step_handler(c, send_textr)

    # Если произошла ошибка
    except:
        # Если пользователь пытается выбрать язык
        if message.text == "/start":
            bot.send_message(message.chat.id, text="Select a language ⤵️ ", reply_markup=markup)

        # Если пользователь ошибся
        else:
            bot.send_message(message.chat.id, "Неправильное название страны или написано не на английском языке.")

# Англиский
def send_texte(message):
    # Если все по плану
    try:
        # Задаем локацию через сообщение пользователя
        location = covid.get_status_by_country_name(message.text)
        answer = f"<b>Active patients:</b> " + str(location['active']) + "\n" f"<b>Total sick:</b> " + str(location['confirmed']) + "\n" f"<b>Country:</b> " + str(location['country']) + "\n" f"<b>Cured:</b> " + str(location['recovered']) + "\n" f"<b>Total number of deaths:</b> " + str(
        location['deaths']) + "\n" f"<b>New infected ones:</b> " + str(location['new_cases']) + "\n" f"<b>New deaths:</b> " + str(location['new_deaths']) + "\n" f"<b>Number of tests:</b> " + str(location['total_tests'])
        p = bot.reply_to(message, answer, parse_mode='html')
        bot.register_next_step_handler(p, send_texte)

    # Если произошла ошибка
    except:
        # Если пользователь пытается выбрать язык
        if message.text == "/start":
            bot.send_message(message.chat.id, text="Select a language ⤵️ ", reply_markup=markup)

        # Если пользователь ошибся
        else:
            bot.send_message(
                message.chat.id, "The name of the country is incorrect or is not written in English.")

# Азербайджанский
def send_texta(message):
    # Если все по плану
    try:
        # Задаем локацию через сообщение пользователя
        location = covid.get_status_by_country_name(message.text)
        answer = f"<b>Aktiv xəstə sayı:</b> " + str(location['active']) + "\n" f"<b>Cəmi xəstə sayı:</b> " + str(location['confirmed']) + "\n" f"<b>Ölkənin adı:</b> " + str(location['country']) + "\n" f"<b>Müalicə sayı:</b> " + str(
        location['recovered']) + "\n" f"<b>Ölənlərin ümumi sayı:</b> " + str(location['deaths']) + "\n" f"<b>Yeni yoluxma sayı:</b> " + str(location['new_cases']) + "\n" f"<b>Yeni ölüm sayı:</b> " + str(location['new_deaths']) + "\n" f"<b>Testlərin sayı:</b> " + str(location['total_tests'])
        p = bot.reply_to(message, answer, parse_mode='html')
        bot.register_next_step_handler(p, send_texta)

    # Если произошла ошибка
    except:
        # Если пользователь пытается выбрать язык
        if message.text == "/start":
            bot.send_message(message.chat.id, text="Select a language ⤵️ ", reply_markup=markup)

        # Если пользователь ошибся
        else:
            bot.send_message(message.chat.id, "Ölkənin adı səhvdir və ya ingilis dilində yazılmayıb.")

if __name__ == "__main__":
    print("Successful!!!")

bot.polling(none_stop=True)

input()