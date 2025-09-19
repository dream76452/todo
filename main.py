import telebot
from telebot import types
from datetime import datetime
global data,time
data,time="",""
#my secret api
with open('api.txt') as f:
    API = f.read().strip()
bot = telebot.TeleBot(API)

#my buttons
markup = types.InlineKeyboardMarkup()
create = types.InlineKeyboardButton("Create task",callback_data="create")
task = types.InlineKeyboardButton("Task",callback_data="task")
complete = types.InlineKeyboardButton("Complete task",callback_data="complete")
make = types.InlineKeyboardButton("I make task",callback_data="make")

markup.add(create,make)
markup.add(task,complete)

@bot.message_handler(commands=['start'])
def start(message):
    now = datetime.now()
    bot.send_message(message.chat.id,f"Hello, this is todo bot. now - {now}",reply_markup=markup)

@bot.callback_query_handler(func=lambda call: True)
def callback(call):
    if call.data == "create":
        bot.send_message(call.message.chat.id,"Print task:")
        bot.register_next_step_handler(call.message,create_task)
    elif call.data == "task":
        with open("task.txt") as f:
            bot.send_message(call.message.chat.id,f.read().strip())
    elif call.data == "complete":
        with open("complete.txt") as f:
            bot.send_message(call.message.chat.id,f.read().strip())
    elif call.data == "make":
        bot.send_message(call.message.chat.id,"Print make task:")
        bot.register_next_step_handler(call.message,make_task)
def create_task(message):
    bot.send_message(message.chat.id,"Print deadline:")
    global data
    data = message.text
    with open("task.txt","a") as f:
        f.write(f'\n{data}')
    bot.register_next_step_handler(message,time)
def time(message):
    global data
    time = message.text.strip().split()
    while True:
        if datetime(int(time[0]),int(time[1]),int(time[2]),int(time[3]),int(time[4]),int(time[5])) == datetime.now():
            bot.send_message(message.chat.id,f' Your task: {data}')  

    
def make_task(message):
    data = message.text
    with open("task.txt") as f:
        data_2 = f.read().strip()
    with open("task.txt",'w') as f:
        f.write(data_2.replace(data,""))
    with open("complete.txt",'a') as f:
        f.write(f"{data}\n")

 

bot.infinity_polling()