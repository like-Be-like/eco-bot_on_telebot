import os
import random
import telebot
from bot_logic import gen_pass, gen_emodji, flip_coin 
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
from dotenv import load_dotenv


load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)
list = []
point = 0


@bot.message_handler(commands=['start'])
def start(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn_start = KeyboardButton('🚀 Старт')
    keyboard_2.add(btn_start)
    bot.send_message(message.chat.id, 'Привет, я твой бот эколог, нажми кнопку ниже, чтобы начать', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == '🚀 Старт')
def send_question(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Заполнить анкету📝')
    btn2 = KeyboardButton('Пропустить▶️')
    keyboard_2.add(btn1, btn2)
    bot.send_message(message.chat.id, 'Не хочешь для начала заполнить анкету?', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == 'Заполнить анкету📝')
def make_profile_1(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Музык')
    btn2 = KeyboardButton('Вумен')
    keyboard_2.add(btn1, btn2)
    msg = bot.send_message(message.chat.id, 'Для начала расскажи немного о себе, это никак не повлияет на работу бота: выбери свой пол', reply_markup=keyboard_2)
    bot.register_next_step_handler(msg, make_profile_2)



def make_profile_2(message):
    gender = message.text
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Профи-эколог')
    btn2 = KeyboardButton('Эколог-любитель')
    keyboard_2.add(btn1, btn2)
    msg = bot.send_message(message.chat.id, f'И так, {gender}, какой ты эколог?', reply_markup=keyboard_2)
    bot.register_next_step_handler(msg, make_profile_3)



def make_profile_3(message):
    level = message.text
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn = KeyboardButton('Продолжить▶️')
    keyboard_2.add(btn)
    bot.send_message(message.chat.id, f'''Поздравляю, теперь ты официально {level}!
Нажми кнопку ниже, чтобы продолжить''', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == 'Продолжить▶️')
def show_menu(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Тест✅')
    btn2 = KeyboardButton('Игра🕹️')
    btn3 = KeyboardButton('Рекомендации🧾')
    btn4 = KeyboardButton('Полезные ссылки🔗')
    btn5 = KeyboardButton('Перезапуск🌌')
    keyboard_2.add(btn1, btn2)
    keyboard_2.add(btn3, btn4)
    keyboard_2.add(btn5)
    bot.send_message(message.chat.id, 'Выбери пункт меню:', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == 'Пропустить▶️')
def show_menu(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Тест✅')
    btn2 = KeyboardButton('Игра🕹️')
    btn3 = KeyboardButton('Рекомендации🧾')
    btn4 = KeyboardButton('Полезные ссылки🔗')
    btn5 = KeyboardButton('Перезапуск🌌')
    keyboard_2.add(btn1, btn2)
    keyboard_2.add(btn3, btn4)
    keyboard_2.add(btn5)
    bot.send_message(message.chat.id, 'Выбери пункт меню:', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == 'Полезные ссылки🔗')
def send_url(message):
    keyboard_1 = InlineKeyboardMarkup()
    btn1 = url_button_1 = InlineKeyboardButton(text='Сайт для изучения', url='https://ru.wikipedia.org/wiki/Экология')
    btn2 = url_button_2 = InlineKeyboardButton(text='Сайт для поддержки', url='https://ecologyfund.ru/')
    keyboard_1.add(url_button_1, url_button_2)
    bot.send_message(message.chat.id, 'Вот ссылки на полезные ресурсы:', reply_markup=keyboard_1)



@bot.message_handler(func=lambda message: message.text == 'Рекомендации🧾')
def send_rec(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Да')
    btn2 = KeyboardButton('Назад в меню 🔙')
    keyboard_2.add(btn1)
    keyboard_2.add(btn2)
    bot.send_message(message.chat.id, 'Хочешь получить экологические рекомендации?', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == 'Перезапуск🌌')
def back_to_start(message):
    start(message)



@bot.message_handler(func=lambda message: message.text == 'Тест✅')
def send_test(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Погнали🦼')
    btn2 = KeyboardButton('Назад в меню 🔙')
    keyboard_2.add(btn1)
    keyboard_2.add(btn2)
    bot.send_message(message.chat.id, '''✨✨✨Насколько ты эколог✨✨✨
Тест будет проходить в 3 раунда, в каждом 1 правильный ответ
Начнём?''', reply_markup=keyboard_2)



@bot.message_handler(func=lambda message: message.text == 'Погнали🦼')
def send_test_2(message):
    keyboard_1 = InlineKeyboardMarkup()
    btn1 = InlineKeyboardButton(text='Начать с себя, перестать мусорить', callback_data='action_1')
    btn2 = InlineKeyboardButton(text='Меньше играть в компьютер', callback_data='action_2')
    btn3 = InlineKeyboardButton(text='Питаться полезной едой', callback_data='action_3')
    keyboard_1.add(btn1)
    keyboard_1.add(btn2)
    keyboard_1.add(btn3)
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Назад в меню 🔙')
    keyboard_2.add(btn1)
    bot.send_message(message.chat.id, 'Раунд первый: Как ты можешь помочь природе?', reply_markup=keyboard_1)
    bot.send_message(message.chat.id, 'Нажми ниже, чтобы вернуться в меню', reply_markup=keyboard_2)



@bot.callback_query_handler(func=lambda call:True)
def callback(call):
    if call.message:
        global point
        if call.data == 'action_1':
            point+=1 
            keyboard_1 = InlineKeyboardMarkup()
            btn1 = InlineKeyboardButton(text='Наука, изучающая интегралы', callback_data='action_4')
            btn2 = InlineKeyboardButton(text='Наука о взаимодействиях живых организмов между собой и с их средой обитания', callback_data='action_5')
            btn3 = InlineKeyboardButton(text='Наука о утилизаци мусора', callback_data='action_6')
            keyboard_1.add(btn1)
            keyboard_1.add(btn2)
            keyboard_1.add(btn3)
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text='Раунд второй: Что такое экология?', reply_markup=keyboard_1)
        elif call.data == 'action_2' or call.data == 'action_3':
            keyboard_1 = InlineKeyboardMarkup()
            btn1 = InlineKeyboardButton(text='Наука, изучающая интегралы', callback_data='action_4')
            btn2 =  InlineKeyboardButton(text='Наука о взаимодействиях живых организмов между собой и с их средой обитания', callback_data='action_5')
            btn3 = InlineKeyboardButton(text='Наука о утилизаци мусора', callback_data='action_6')
            keyboard_1.add(btn1)
            keyboard_1.add(btn2)
            keyboard_1.add(btn3)
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text='Раунд второй: Что такое экология?', reply_markup=keyboard_1)
        elif call.data == 'action_5':
            point+=1 
            keyboard_1 = InlineKeyboardMarkup()
            btn1 = InlineKeyboardButton(text='Быстро разряжаются телефоны', callback_data='action_7')
            btn2 = InlineKeyboardButton(text='Медленный интернет', callback_data='action_8')
            btn3 = InlineKeyboardButton(text='Загрязнение биосферы планеты', callback_data='action_9')
            keyboard_1.add(btn1)
            keyboard_1.add(btn2)
            keyboard_1.add(btn3)
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text='Раунд третий: в чём экологическая проблема?', reply_markup=keyboard_1)
        elif call.data == 'action_4' or call.data == 'action_6':
            keyboard_1 = InlineKeyboardMarkup()
            btn1 = InlineKeyboardButton(text='Быстро разряжаются телефоны', callback_data='action_7')
            btn2 = InlineKeyboardButton(text='Медленный интернет', callback_data='action_8')
            btn3 = InlineKeyboardButton(text='Загрязнение биосферы планеты', callback_data='action_9')
            keyboard_1.add(btn1)
            keyboard_1.add(btn2)
            keyboard_1.add(btn3) 
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text='Раунд третий: в чём экологическая проблема?', reply_markup=keyboard_1)
        elif call.data == 'action_9':
            point+=1 
            bot.answer_callback_query(call.id, text="Теперь итоги!")
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=f'Игра окончена, ты набрал {int(point)} бала из 3')
        elif call.data == 'action_7' or call.data == 'action_8':
            bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text=f'Игра окончена, ты набрал {int(point)} бала из 3')



@bot.message_handler(func=lambda message: message.text == 'Игра🕹️')
def game(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Поехали🏎️')
    btn2 = KeyboardButton('Назад в меню 🔙')
    keyboard_2.add(btn1)
    keyboard_2.add(btn2)
    bot.send_message(message.chat.id, '''✨✨✨Экологический коллапс✨✨✨
Твоя задача написать 3 экологичное действие, а после выполнить то из них, которое выбиру я
Начнём?''', reply_markup=keyboard_2)
    


@bot.message_handler(func=lambda message: message.text  == 'Поехали🏎️')
def step_game_1(message):
    keyboard_2 = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton('Назад в меню 🔙')
    keyboard_2.add(btn1)
    msg = bot.send_message(message.chat.id, 'Напиши первое действие', reply_markup=keyboard_2)
    bot.register_next_step_handler(msg, step_game_2)


def step_game_2(message):
    list.append(message.text)
    msg = bot.reply_to(message, 'Отлично! Теперь напиши второе')
    bot.register_next_step_handler(msg, step_game_3)


def step_game_3(message):
    list.append(message.text)
    msg = bot.reply_to(message, 'И, на конец, третье')
    bot.register_next_step_handler(msg, step_game_4)


def step_game_4(message):
    list.append(message.text)
    case = random.choice(list)
    bot.reply_to(message, f'''И так, барабанная дробь🥁🥁🥁
Ты будешь выполнять дело: {case}
Игра окончена, приходи снова, как захочешь сделать что-то экологичное!''')



@bot.message_handler(func=lambda message: message.text == 'Назад в меню 🔙')
def back_to_show_menu(message):
    show_menu(message)



@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
    


bot.infinity_polling()
