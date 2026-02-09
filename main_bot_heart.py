import telebot
from telebot import types


def triangle(size: int, b):
    x = 1
    max_size = size * 2 - 1
    down_triangle = []
    for i in range(size):
        space = (max_size - x) // 2
        c = (space * '⠀' + b * x + space * '⠀')
        down_triangle.append(c)
        x += 2

def triangle_reverse(size: int, b):
    res = ''
    max_size = size
    space = 0
    while max_size >= 1:
        res += space * '⠀' + b * max_size + space * '⠀' + '\n'
        space += 1
        max_size -= 2
    return res


def head(size: int, b):
    res = ''
    if size % 2 == 0:
        x = (size - 6) // 2
        res += f'  {x * b}⠀⠀⠀⠀{x * b}  \n'
        res += f'{(x + 2) * b}⠀⠀{(x + 2) * b}\n'
    else:
        x = (size - 5) // 2
        res += f' {x * b}⠀⠀⠀{x * b}⠀\n'
        res += f'{(x + 2) * b}⠀{(x + 2) * b}\n'
    return res

x = head(12, 'x')
y = triangle_reverse(12, 'x')


bot = telebot.TeleBot('6723808488:AAE507g8ImrAZ4ueXqidwjGFlmAg6BDyfg0')
bot.set_my_commands([
    telebot.types.BotCommand('/info', 'Информация, как пользоваться ботом'),
    telebot.types.BotCommand('/start', 'Перезапуск бота'),
    telebot.types.BotCommand('/makeheart', 'Создать сердце с именем'),
    # telebot.types.BotCommand('/printheart','Отправить сердце')
])


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    bot.send_message(message.chat.id,
                     text=f'👋 Приветствуем {message.from_user.first_name}, это Бот по оптравке сердечек с твоим именем',
                     reply_markup=markup)

@bot.message_handler(commands=['makeheart'])
def message_of_future_heart(message: types.Message):
    if message.text == '/makeheart':
        msg = bot.send_message(message.chat.id, 'Введите имя:')
        bot.register_next_step_handler(msg, send_heart)
def send_heart(message):
    a = message.text
    bot.send_message(message.chat.id,
                    head(len(a), 'X') + f'ХХ{a}ХХ\n' + triangle_reverse(len(a), 'X')
                    )



bot.polling(none_stop=True)

# import time
# from functools import lru_cache
#
# n = 10_000_000
# data = [2.0] * n
#
# def func():
#     return [x * 1.1 for x in data]
#
# @lru_cache(None)
# def cache_func():
#     return tuple(x * 1.1 for x in data)
#
# t = time.perf_counter()
# func()
# print("без кеша:", time.perf_counter() - t)
#
# t = time.perf_counter()
# cache_func()
# print("кеш первый:", time.perf_counter() - t)
#
# t = time.perf_counter()
# cache_func()
# print("кеш второй:", time.perf_counter() - t)