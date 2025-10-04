#БОТ ФИЛЬМОВ(код)

import telebot
from telebot import apihelper
import sqlite3

#Прописываем ТОКЕН бота
bot = telebot.TeleBot("5244071011:AAEw0V4_p7uKbIwifaTGpZ818O6i6isInPQ")
token = '5244071011:AAEw0V4_p7uKbIwifaTGpZ818O6i6isInPQ'
idlist = []

Films = {
	'1': {'name':"Марсианин 👽", 'url':"https://www.hdfilmlenta.com/load/fantastika/marsianin_the_martian_2015_onlajn/9-1-0-1476"},

	'2': {'name':"Кто я? 👨‍💻", 'url':"https://youtu.be/A7A33tQyLmc"},

	'3': {'name':"Интерстеллар 👨‍🚀", 'url':"http://zr.tabfil.me/610-interstellar-2014-smotret-onlayn.html"},

	'4': {'name':"Царство небесное ⚔️", 'url':"https://rezka.ag/films/action/7218-carstvo-nebesnoe-2005.html"},

	'5': {'name':"Мальчик в полосатой пижаме 👦", 'url':"https://www.hdfilmlenta.com/load/voennye/3036-malchik-v-polosatoy-pizhame-the-boy-in-the-striped-pyjamas-2008-onlayn.html"},

	'6': {'name':"Легенда♟", 'url':"https://kinogo.film/films/74-legenda.html"},

	'7': {'name':"Клаустрофобы 🎭", 'url':"https://kinogo.zone/films/1575-klaustrofoby-hd-movietops13.html"},

    '8': {'name':"Кингсман 1 🤵", 'url':"https://lamafilm.club/film/1-kingsman/"},

	'9': {'name':"Любовь и монстры 👻", 'url':"https://kinogo.zone/films/7512-love-and-monsters-2020-film-v3.html"},

	'10': {'name':"Человек, который изменил всё 👨‍🦱", 'url':"https://rezka.ag/films/drama/252-chelovek-kotoryy-izmenil-vse-2011.html"},

	'11': {'name':"Годзилла 🦍", 'url':"https://rezka.ag/films/fiction/1671-godzilla-2014.html"},

	'12': {'name':"Социальная сеть 🌐", 'url':"https://kinogo.zone/films/3297-socialnaya-set.html"},

	'13': {'name':"Суини Тодд, демон-парикмахер с Флит-стрит", 'url':"http://baskino.me/films/dramy/1971-suini-todd-demon-parikmaher-s-flit-strit.html"},

	'14': {'name':"Всё или ничего(2005)", 'url':"https://rezka.ag/films/drama/1643-vse-ili-nichego-2005.html"},

	'15': {'name':"Разлом Сан-Андреас", 'url':"https://biz11.lord-film-cc.me/86882-razlom-san-andreas-2015.html"},

	'16': {'name':"Планета обезьян 🐒", 'url':"https://rezka.ag/films/action/3456-planeta-obezyan-2001.html"},

	'17': {'name':"Джуманджи: зов джунглей", 'url':"https://id25.lordfilm.codes/22408-dzhumandzhi-zov-dzhungley.html"},

	'18': {'name':"Подольские курсанты 👨🏻‍🎓", 'url':"https://filmix.ac/films/drama/150082-03s04-podolskie-kursanty-2020.html"},

	'19': {'name':"Т-34 💣", 'url':"https://www.youtube.com/watch?v=H2XsHjG1IUg"},

	'20': {'name':"Падение луны 🌑", 'url':"https://kinostar.me/2320-padenie-luny-2022.html"},

	'21': {'name':"Извержение 🌋", 'url':"https://www.youtube.com/watch?v=X3fMWIzrnWw"},

	'22': {'name':"Тупой и еще тупее 2", 'url':"https://www.youtube.com/watch?v=loowTbfmVl4"},

	'23': {'name':"Поезд в Пусан 🚉", 'url':"https://gidonline.io/film/poezd-v-pusan/"},

	'24': {'name':"Поезд в Пусан 2 🚉", 'url':"https://kinogo.zone/films/3868-poezd-v-pusan-2-poluostrov-blu-ray.html"},

	'25': {'name':"Телепорт 2008 👾", 'url':"https://rezka.ag/films/action/1556-teleport-2008.html"},

	'26': {'name':"Удача 🍀", 'url':"http://baskino.me/films/multfilmy/33956-udacha.html"},

	'27': {'name':"Анчартед 🧙‍♂", 'url':"https://zetfix.online/films/ancharted-na-kartah-ne-znachitsja/"},

	'28': {'name':"Кто наш папа, чувак?", 'url':"https://kinodrive.club/5143-kto-nash-papa-chuvak.html"},

	'29': {'name':"Афера оливера твиста", 'url':"https://hdrezka.re/novinki-ordinary/1246-afera-olivera-tvista.html"},

	'30': {'name':"Круиз по джунглям", 'url':"https://kinostar.me/957-kruiz-po-dzhungljam-2021.html"},

	'31': {'name':"Мост в террабитию", 'url':"https://filmix.ac/films/drama/2795-most-v-terabitiyu.html"},

	'32': {'name':"Наемник", 'url':"http://ag.lordfilms-s.tube/31126-film-naemnik-2017.html"},

	'33': {'name':"Гудбай, Америка", 'url':"https://kinogo.zone/films/3467-gudbay-amerika-2020-comedy-hd.html"},

	'34': {'name':"Приключения Паддингтона 🐻", 'url':"https://kinogo.biz/26888-prikljuchenija-paddingtona.html"},

	'35': {'name':"Малыш на драйве", 'url':"https://kinogo.biz/29491-malysh-na-drajve.html"},

	'36': {'name':"Синяя бездна 🦈", 'url':"https://kinogo.biz/27592-sinjaja-bezdna.html"},

	'37': {'name':"Третий лишний", 'url':"https://filmix.biz/series/komedia/170215-tretiy-lishniy-2024.html"},
	}

def kod(a):
	s = ''
	for i in str(a):
		if i == '#':
			continue
		else:
			s = s + i
		return s

#Придаем клавиатуре значение
button1 = telebot.types.InlineKeyboardButton(text = 'Скачать 📲', url ="https://t.me/Archive_YF")

#При команде старт
@bot.message_handler(commands=['start'])
def message(message):
	id = message.from_user.id
	name = message.from_user.first_name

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
	
	bot.send_message(message.chat.id, "Привет " + name + ", скиньте код фильма")

#Вид сообщения пользователя
@bot.message_handler(content_types=['text'])
def work(message):
	try:
		keyboard = telebot.types.InlineKeyboardMarkup()
		button = telebot.types.InlineKeyboardButton(text = 'Смотреть 🍿', url=Films[kod(message.text)]['url'])

		keyboard.add(button)
		#keyboard.add(button1)

		bot.reply_to(message, Films[kod(message.text)]['name'], reply_markup=keyboard)

	except:
		bot.reply_to(message, 'Неправильный код')


if __name__ == "__main__":
	print("Бот запущен!")



bot.polling( none_stop = True )
