import random
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    filters,
)
from config import tiken

button = InlineKeyboardButton("Текст кнопки", callback_data="action_name")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keep = [[
        InlineKeyboardButton("главное меню", callback_data="main_menu")
    ]]

    reply_markup = InlineKeyboardMarkup(keep)

    await update.message.reply_text(
        "Привет:)! я бот который помогает с школой. я могу дать тебе задачи,контрольные,правила,калькулятор.\n если тебе понадобится помощь то обращайся.",
        reply_markup=reply_markup)


async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("быстрые команды:/start\n/help\n/pravilo")


async def calculator(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard6 = [
        [
            InlineKeyboardButton("назад", callback_data="nazad")
        ]

    ]
    reply_markup = InlineKeyboardMarkup(keyboard6)


    await query.edit_message_text(
        "вы врежиме калькулятора. используйте его только если вы не можете посчитать, у вас есть и свои мозги.",reply_markup=reply_markup)




async def calculator_answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    player_question = update.message.text
    try:
        result = eval(player_question)
        await update.message.reply_text(f"Ответ {result}")
    except:
        await update.message.reply_text(f"Извините, произошла ошибка. Повторите запрос.")





async def math(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text("📐 **Математика**\n\n"
                                  "Вы в режиме математики! Изучайте и повторяйте формулы:\n\n"
                                  "• (a + b)² = a² + 2ab + b²\n"
                                  "• Теорема Пифагора: a² + b² = c²\n"
                                  "• Площадь круга: S = πr²\n"
                                  "• Объем куба: V = a³")


async def russian(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text("""1. Части речи:
       Самостоятельные: существительное, прилагательное, глагол, наречие, местоимение, числительное.
       Служебные: предлог, союз, частица.

       2. Склонения существительных:
       1 склонение — окончание -а, -я (м.р., ж.р.).
       2 склонение — м.р. без -а/-я и ср.р. на -о, -е.
       3 склонение — ж.р. на мягкий знак (ночь, тетрадь).

       3. Род существительных:
       м.р. — он (стол);
       ж.р. — она (книга);
       ср.р. — оно (окно).

       4. Правописание НЕ:
       С прилагательными и наречиями:
       - пишется слитно, если можно заменить синонимом: неинтересный = скучный.
       - раздельно, если есть противопоставление: не интересный, а скучный.

       С глаголами и деепричастиями — всегда раздельно: не сделал, не читая.

       5. Правописание Н и НН:
       В прилагательных:
       - суффиксы -ан-, -ян-, -ин- → 1 Н (глиняный);
       - в причастиях прош. времени с суф. -енн-, -нн- → 2 Н (решённый, варёный).
       В кратких причастиях — чаще 1 Н (решён).

       6. Правописание суффиксов прилагательных:
       -ив- / -ев-: под ударением -ив- (красивый), без ударения -ев- (синий — исключение).

       7. Мягкий знак:
       После шипящих в конце существительных ж.р. — мягкий знак: ночь, мышь.
       В глаголах:
       в инфинитиве: читать, смотреть.
       в 2 лице ед. числа: читаешь, смотришь.

       8. Знаки препинания в сложных предложениях:
       Сложносочинённое: части соединены союзами (и, но, или). Запятая ставится, если части самостоятельны.
       Сложноподчинённое: есть главное и придаточное, союзные слова (что, когда, потому что). Придаточное отделяется запятыми.

       9. Причастный оборот:
       Если причастие с зависимыми словами стоит после слова, которое определяет → оборот выделяется запятыми:
       Книга, написанная автором, была популярна.
       Если стоит перед словом → запятые чаще не нужны:
       Написанная автором книга была популярна.""")


async def english(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await query.edit_message_text("""1. Части речи:
    Noun — существительное (book)
    Verb — глагол (play)
    Adjective — прилагательное (big)
    Adverb — наречие (quickly)

    2. Артикли:
    a / an — "какой-то" (a dog, an apple)
    the — "конкретный" (the sun, the dog we saw)

    3. Времена (очень кратко):
    Present Simple — действие регулярно:
    I play.
    He plays.

    Present Continuous — действие сейчас:
    I am playing.
    He is playing.

    Past Simple — действие было:
    I played.
    He played.

    Future Simple — будет:
    I will play.

    4. Местоимения:
    I — я
    You — ты/вы
    He / She / It — он / она / оно
    We — мы
    They — они

    5. To be (быть):
    I am
    You are
    He/She/It is
    We/You/They are""")

async def primer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard5 = [
        [
            InlineKeyboardButton("матеша", callback_data="math3"),
            InlineKeyboardButton("русский", callback_data="russian3"),
            InlineKeyboardButton("англ яз", callback_data="english3"),

        ]

    ]

    reply_markup = InlineKeyboardMarkup(keyboard5)
    await query.edit_message_text(
        "выберите кнопку:"
        ""
        ""
        ""
        "",
        reply_markup=reply_markup)


async def proverka(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard4 = [
        [
            InlineKeyboardButton("матеша", callback_data="math2"),
            InlineKeyboardButton("русский", callback_data="russian2"),
            InlineKeyboardButton("англ яз", callback_data="english2"),

        ]

        ]

    reply_markup = InlineKeyboardMarkup(keyboard4)
    await query.edit_message_text(
        "выберите кнопку:"
        ""
        ""
        ""
        "",
        reply_markup=reply_markup)

async def praktik(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard3 = [
        [
            InlineKeyboardButton("проверка знаний на правила", callback_data="proverka"),
            InlineKeyboardButton("решить задачу", callback_data="primer")
        ],
        [
            InlineKeyboardButton("назад", callback_data="nazad")
        ]
    ]


    reply_markup = InlineKeyboardMarkup(keyboard3)
    await query.edit_message_text(
        "выберите кнопку:"
        ""
        ""
        ""
        "",
        reply_markup=reply_markup)


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "pomosh":
        await help_callback(query)
    elif query.data == "main_menu":
        await menu_callback(update, context)
    elif query.data == "spravochnik":
        await cpravochnik(update, context)
    elif query.data == "back":
        await nazad(update, context)
    elif query.data == "calculator":
        await calculator(update, context)
    elif query.data == "math":
        await math(update, context)
    elif query.data == "russian":
        await russian(update, context)
    elif query.data == "english":
        await english(update, context)
    elif query.data == "praktik":
        await praktik(update, context)
    elif query.data == "nazad":
        await nazad(update, context)
    elif query.data == "proverka":
        await proverka(update, context)
    elif query.data == "primer":
        await primer(update, context)


async def cpravochnik(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard2 = [
        [
            InlineKeyboardButton("матеша", callback_data="math"),
            InlineKeyboardButton("русский", callback_data="russian"),
            InlineKeyboardButton("англ яз", callback_data="english"),

        ],

        [
            InlineKeyboardButton("назад", callback_data="nazad")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard2)
    await query.edit_message_text(
        "выберите:"
        ""
        ""
        ""
        "",
        reply_markup=reply_markup
    )


async def nazad(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # Кнопки главного меню
    keyboard = [
        [
            InlineKeyboardButton("📚 Справочник", callback_data="spravochnik"),
            InlineKeyboardButton("📝 Практика", callback_data="praktik"),
            InlineKeyboardButton("🧮 Калькулятор", callback_data="calculator"),
            InlineKeyboardButton("ℹ️ Помощь", callback_data="pomosh")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.edit_message_text(
        "📚 Главное меню:\n\n"
        "/start - приветствие\n"
        "/help - помощь\n"
        "/pravilo - полезное правило\n"
        "/menu - показать это меню",
        reply_markup=reply_markup
    )


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # Кнопки главного меню
    keyboard = [
        [
            InlineKeyboardButton("📚 Справочник", callback_data="spravochnik"),
            InlineKeyboardButton("📝 Практика", callback_data="praktik"),
            InlineKeyboardButton("🧮 Калькулятор", callback_data="calculator"),
            InlineKeyboardButton("ℹ️ Помощь", callback_data="pomosh")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await query.edit_message_text(
        "📚 Главное меню:\n\n"
        "/start - приветствие\n"
        "/help - помощь\n"
        "/pravilo - полезное правило\n"
        "/menu - показать это меню",
        reply_markup=reply_markup
    )


async def help_callback(query):
    help_text = """
    Помощь по боту:

    /start - начать работу
    /menu - главное меню
    /help - справка

    Функции меню:
     - 📚Учебник - правила и формулы
     - 📝Задачи - практические задания
     - ℹ️Помощь - это справка

     Для навигации используйте кнопки!
    """

    await query.edit_message_text(help_text)


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📚 Главное меню:\n\n"
                                    "/start - приветствие\n"
                                    "/help - помощь\n"
                                    "/pravilo - полезное правило\n"
                                    "/menu - показать это меню")

    # Кнопки в строку
    keyboard = [
        [
            InlineKeyboardButton("📚 Справочник", callback_data="spravochnick"),
            InlineKeyboardButton("📝 Практика", callback_data="praktik"),
            InlineKeyboardButton("🧮 Калькулятор", callback_data="calculator"),
            InlineKeyboardButton("ℹ️ Помощь", callback_data="pomosh")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("главное меню:", reply_markup=reply_markup)


# меню: /start - приветствие и краткое описание\n/help - помощь\n /pravilo - повторение
async def pravilo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("повторим правилo:на 0 делить нельзя!")


def main():
    token = tiken
    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("praktik", praktik))
    app.add_handler(CommandHandler("menu", menu))
    app.add_handler(CommandHandler("help", help))
    app.add_handler(CommandHandler("calculator", calculator))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(CommandHandler("cpravochnik", cpravochnik))
    app.add_handler(CommandHandler("pravilo", pravilo))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, calculator_answer))
    # запускаем бота
    app.run_polling()


# матеша

if __name__ == "__main__":
    main()