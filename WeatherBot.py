#БОТ ПОГОДА(v3)
 
#Импортируем нужные модули
from pyowm import OWM
import telebot
 
#Источник информации (Ключ сайта)
owm = OWM('664309b848a6641c7ef5b65ce7dd4d93')
 
#Прописываем ТОКЕН бота
bot = telebot.TeleBot("1413541166:AAHIPcLG0yGVcHxlUTMjAia34JPrWFabfyo")
token = '1413541166:AAHIPcLG0yGVcHxlUTMjAia34JPrWFabfyo'
 
#Источник информации
mgr = owm.weather_manager()
 
#Создаем клавиатуру
keyboard2 = telebot.types.ReplyKeyboardMarkup()
keyboard3 = telebot.types.ReplyKeyboardMarkup()
keyboard4 = telebot.types.ReplyKeyboardMarkup()
markup = telebot.types.InlineKeyboardMarkup()
 
#Придаем клавиатуре значение
keyboard2.add('Баку', 'Истамбул', 'Санкт-Петербург', 'Вашингтон', 'Москва', 'Лондон', 'Оттава', 'Мадрид', 'Нур-Султан', 'Ташкент', 'Абу-Даби', 'Ашхабад', 'Лиссабон', 'Париж', 'Берлин')
keyboard3.add('Baku', 'Istanbul', 'Saint Petersburg', 'Washington', 'Moscow', 'London', 'Ottawa', 'Madrid', 'Nur-Sultan', 'Tashkent', 'Abu Dhabi', 'Ashgabat', 'Lisbon', 'Paris', 'Berlin')
keyboard4.add('Bakı',' İstanbul',' Sankt-Peterburq',' Vaşinqton',' Moskva',' London',' Ottava',' Madrid','Nur-Sultan',' Daşkənd',' Abu-Dabi',' Aşqabad',' Lissabon',' Paris',' Berlin')
markup.add(telebot.types.InlineKeyboardButton(text='Русский 🇷🇺', callback_data=3))
markup.add(telebot.types.InlineKeyboardButton(text='Azərbaycan 🇦🇿', callback_data=4))
markup.add(telebot.types.InlineKeyboardButton(text='English 🇬🇧', callback_data=5))

#Вид сообщения пользователя
@bot.message_handler(content_types=['text'])

#При команде старт
@bot.message_handler(commands=['start'])

#Отправка сообщений
def starting(message):
 
    #Сообщение пользователю при команде старт, в конце дописываем команду  "reply_markup=keyboard2" для того чтобы после сообщения открылась клавиатура
    if message.text == "/start":
        name = message.from_user.first_name
        bot.send_message(message.chat.id, text= name + ", select a language ⤵️", reply_markup=markup)
        
#Даем возможность выбрать язык
#Получаем данные 
@bot.callback_query_handler(func=lambda call: True)
def query_handler(call):
 
    #Строка уведомления 
    bot.answer_callback_query(callback_query_id=call.id, text='OK ✌️')
    answer = ''
    #Русский
    if call.data == '3':
        answer = 'Привет, я бот, я могу информировать тебя о погоде и температуре в любых городах.'
        
        c = bot.send_message(call.message.chat.id, answer, reply_markup=keyboard2)
        bot.register_next_step_handler(c, send_textr)
 
        #Закрываем клавиатуру
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)
         
        #Удаляем сообщение 
        bot.delete_message(call.message.chat.id, call.message.message_id)
 
    #Азербайджанский
    elif call.data == '4':
        answer = 'Salam, mən botam, нər hansı bir şəhərdə hava və temperatur deyə bilərəm.'
        a = bot.send_message(call.message.chat.id, answer, reply_markup=keyboard4)
        bot.register_next_step_handler(a, send_texta)
 
        #Закрываем клавиатуру
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)
        
        #Удаляем сообщение
        bot.delete_message(call.message.chat.id, call.message.message_id)
 
    #Англиский
    elif call.data == '5':
        answer = 'Hi, I\'m a bot, I can tell you the weather and temperature in any city.'
        p = bot.send_message(call.message.chat.id, answer, reply_markup=keyboard3)
        bot.register_next_step_handler(p, send_texte)
 
        #Закрываем клавиатуру
        bot.edit_message_reply_markup(call.message.chat.id, call.message.message_id)
        
        #Удаляем сообщение
        bot.delete_message(call.message.chat.id, call.message.message_id)
 
#Отправка сообщений русская версия
def send_textr(message):
 
    #Если все по плану
    try:
 
        #Задаем значение "observation" через сообщение пользователя
        observation = mgr.weather_at_place( message.text )
        w = observation.weather
 
        #Задаем температуру через сайт
        temp = w.temperature('celsius')["temp"]
 
        #Делаем некий перевод для пользователя
        if w.detailed_status == "clear sky":
            answer = "В городе " + message.text + " сейчас ясно " + "\n"
        elif w.detailed_status == "light snow":
            answer = "В городе " + message.text + " небольшой снег 🌨" + "\n"
        else:
            answer = "В городе " + message.text + " пасмурная погода " + "\n"
        answer += "Температура сейчас в районе " + str(temp) + "\n\n"
 
        #В зависимости от температуры даем совет по одежде
        if temp <= 10:
            answer += "Сейчас ппц как холодно, одевайся по теплее 🌪"
        elif temp <= 20:
            answer +=  "Сейчас ясно 🌤"
        elif temp >= 20:
            answer += "Сейчас жарко ☀️"
 
        #Отправка ответа
        p = bot.send_message(message.chat.id, answer)
        bot.register_next_step_handler(p, send_textr)
 
    #Если текст пользователя не город\страна
    except:
 
        #Добавляем функция для поддержания контакта с пользователем
        if message.text == "Admin":
            answer2 = "Если у вас есть вопросы или идеи по поводу проектов, то обращайтесь по этому нику @Ramil_PY."
            #Отправка ответа
            bot.send_message(message.chat.id, answer2)
 
        #Если пользователь хочет выбрать язык
        if message.text == "/start":
            bot.send_message(message.chat.id, text="Select a language ⤵️ ", reply_markup=markup)
 
        #Если текст пользователя не относится к функциям бота
        else:
            d = bot.send_message(message.chat.id, "Ошибка!")
            bot.register_next_step_handler(d, send_textr)
 
#Отправка сообщений англиская версия
def send_texte(message):
 
    #Если все по плану
    try:
 
        #Задаем значение "observation" через сообщение пользователя
        observation = mgr.weather_at_place( message.text )
        w = observation.weather
 
        #Задаем температуру через сайт
        temp = w.temperature('celsius')["temp"]
 
        #Делаем некий перевод для пользователя
        if w.detailed_status == "clear sky":
            answer = "In the city of " + message.text + " clear sky " + "\n"
        elif w.detailed_status == "light snow":
            answer = "In the city of " + message.text + " light snow 🌨" + "\n"
        else:
            answer = "In the city of " + message.text + " cloudy weather " + "\n"
        answer += "The temperature is now in the area of " + str(temp) + "\n\n"
 
        #В зависимости от температуры даем совет по одежде
        if temp <= 10:
            answer += "It's cold right now, so dress warmly 🌪"
        elif temp <= 20:
            answer +=  "It's cool now 🌤"
        elif temp >= 20:
            answer += "It's hot right now ☀️"
 
        #Отправка ответа
        p = bot.send_message(message.chat.id, answer)
        bot.register_next_step_handler(p, send_texte)
 
    #Если текст пользователя не город\страна
    except:
 
        #Добавляем функция для поддержания контакта с пользователем
        if message.text == "Admin":
            answer3 = "If you have any questions or ideas about the projects, please contact us by this nickname @Ramil_PY."
            #Отправка ответа
            bot.send_message(message.chat.id, answer3)
 
        #Если пользователь хочет выбрать язык
        if message.text == "/start":
            bot.send_message(message.chat.id, text="Select a language ⤵️", reply_markup=markup)
 
        #Если текст пользователя не относится к функциям бота
        else:
            d = bot.send_message(message.chat.id, "Error!")
            bot.register_next_step_handler(d, send_texte)
 
#Отправка сообщений азербайджанская версия
def send_texta(message):
 
    #Если все по плану
    try:
 
        #Задаем значение "observation" через сообщение пользователя
        observation = mgr.weather_at_place( message.text )
        w = observation.weather
 
        #Задаем температуру через сайт
        temp = w.temperature('celsius')["temp"]
 
        #Делаем некий перевод для пользователя
        if w.detailed_status == "clear sky":
            answer = message.text + " şəhərində" + " hava indi aydındır " + "\n"
        elif w.detailed_status == "light snow":
            answer = message.text + " şəhərində" + " kiçik qardır 🌨" + "\n"
        else:
            answer = message.text + " şəhərində" + " buludlu havadır " + "\n"
        answer += "Temperatur indi " + str(temp) + " dərəcədədir " + "\n\n"
 
        #В зависимости от температуры даем совет по одежде
        if temp <= 10:
            answer += "İndi hava soyuqdur, isti geyinin 🌪"
        elif temp <= 20:
            answer +=  "İndi hava sərindir 🌤"
        elif temp >= 20:
            answer += "İndi hava istidir ☀️"
 
        #Отправка ответа
        p = bot.send_message(message.chat.id, answer)
        bot.register_next_step_handler(p, send_texta)
 
    #Если текст пользователя не город\страна
    except:
 
        #Добавляем функция для поддержания контакта с пользователем
        if message.text == "Admin":
            answer1 = "Layihələr haqqında suallarınız və ya fikirləriniz varsa, bu ləqəb ilə əlaqə saxlayın @Ramil_PY."
            #Отправка ответа
            bot.send_message(message.chat.id, answer1)
 
        #Если пользователь хочет выбрать язык
        if message.text == "/start":
            bot.send_message(message.chat.id, text="Select a language ⤵️", reply_markup=markup)
 
        #Если текст пользователя не относится к функциям бота
        else:
            d = bot.send_message(message.chat.id, "Səhvdir!")
            bot.register_next_step_handler(d, send_texta)
 
 
 
 
 
 
 
 
 
 
 
#Команда не дает боту <Заснуть>
bot.polling( none_stop = True )
