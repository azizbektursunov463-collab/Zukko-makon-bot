import asyncio
import logging
import os
from threading import Thread
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN")

# Render Web Service portini ochiq saqlash uchun Flask serveri
web_app = Flask("")


@web_app.route("/")
def home():
  return "Zukko Makon bot ishlamoqda!"


def run_web():
  port = int(os.environ.get("PORT", 8080))
  web_app.run(host="0.0.0.0", port=port)


def keep_alive():
  t = Thread(target=run_web)
  t.daemon = True
  t.start()


# Fanlar va namunaviy savollar
TESTS = {
    "Matematika": [
        ("5 + 7 = ?", ["10", "12", "13", "14"], 1),
        ("9 × 6 = ?", ["45", "52", "54", "56"], 2),
    ],
    "Ona tili": [
        ("Nechta unli harf bor?", ["5", "6", "7", "8"], 1),
        ("Ot nimani bildiradi?", ["Harakat", "Belgi", "Shaxs va narsa", "Son"], 2),
    ],
    "Ingliz tili": [
        ("Apple so'zining tarjimasi?", ["Olma", "Nok", "Uzum", "Anor"], 0),
        (
            "Book so'zining tarjimasi?",
            ["Daftar", "Kitob", "Ruchka", "Qalam"],
            1,
        ),
    ],
    "Tarix": [
        ("Amir Temur qachon tug'ilgan?", ["1336", "1405", "1220", "1441"], 0),
        (
            "Samarqand qaysi davlatda?",
            ["Qozog'iston", "O'zbekiston", "Tojikiston", "Turkiya"],
            1,
        ),
    ],
    "Biologiya": [
        (
            "O'simliklar nima orqali oziqlanadi?",
            ["Fotosintez", "Nafas", "Yugurish", "Uyqu"],
            0,
        ),
        ("Insonda nechta yurak bor?", ["2", "3", "1", "4"], 2),
    ],
    "Geografiya": [
        ("Yerning tabiiy yo'ldoshi?", ["Mars", "Oy", "Quyosh", "Venera"], 1),
        ("Eng katta okean?", ["Atlantika", "Hind", "Tinch", "Shimoliy Muz"], 2),
    ],
    "Fizika": [
        ("Kuch birligi nima?", ["Metr", "Nyuton", "Vatt", "Joul"], 1),
        ("Tok kuchi birligi?", ["Amper", "Volt", "Om", "Metr"], 0),
    ],
    "Kimyo": [
        ("Suv formulasi?", ["CO2", "O2", "H2O", "NaCl"], 2),
        ("Kislorod belgisi?", ["H", "O", "N", "C"], 1),
    ],
    "Informatika": [
        (
            "Kompyuterning miyasi nima?",
            ["Monitor", "Klaviatura", "Protsessor", "Sichqoncha"],
            2,
        ),
        (
            "HTML nima uchun ishlatiladi?",
            ["Veb sahifa", "Rasm chizish", "Hisoblash", "Musiqa"],
            0,
        ),
    ],
    "Adabiyot": [
        ("Alisher Navoiy kim?", ["Shoir", "Olim", "Sportchi", "Sayyoh"], 0),
        (
            "Xamsa asarining muallifi?",
            ["Bobur", "Navoiy", "Furqat", "Muqimiy"],
            1,
        ),
    ],
}


def subjects_keyboard():
  buttons = [
      [InlineKeyboardButton(name, callback_data="subject:" + name)]
      for name in TESTS
  ]
  return InlineKeyboardMarkup(buttons)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
  text = (
      "🎓 ZUKKO MAKON BOTIGA XUSH KELIBSIZ!\n\n"
      "📚 Bepul ta'lim va test platformasi.\n"
      "📝 O'zingizga kerakli fanni tanlang.\n"
      "🏆 Bilimingizni sinab ko'ring!"
  )
  await update.message.reply_text(text, reply_markup=subjects_keyboard())


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
  query = update.callback_query
  await query.answer()

  data = query.data

  if data.startswith("subject:"):
    subject = data.split(":", 1)[1]
    context.user_data["subject"] = subject
    context.user_data["question"] = 0
    context.user_data["score"] = 0
    await show_question(query, context)

  elif data.startswith("answer:"):
    selected = int(data.split(":")[1])
    subject = context.user_data["subject"]
    index = context.user_data["question"]
    question = TESTS[subject][index]

    if selected == question[2]:
      context.user_data["score"] += 1

    context.user_data["question"] += 1
    await show_question(query, context)

  elif data == "menu":
    await query.edit_message_text(
        "📚 Yangi fanni tanlang:", reply_markup=subjects_keyboard()
    )


async def show_question(query, context):
  subject = context.user_data["subject"]
  index = context.user_data["question"]
  questions = TESTS[subject]

  if index >= len(questions):
    score = context.user_data["score"]
    total = len(questions)

    keyboard = InlineKeyboardMarkup(
        [[InlineKeyboardButton("🔄 Yana test ishlash", callback_data="menu")]]
    )

    await query.edit_message_text(
        f"🏆 TEST YAKUNLANDI!\n\n"
        f"📚 Fan: {subject}\n"
        f"✅ To'g'ri javoblar: {score}/{total}\n"
        f"⭐ Natija: {score * 100 // total}%",
        reply_markup=keyboard,
    )
    return

  question, options, correct = questions[index]

  keyboard = [
      [InlineKeyboardButton(option, callback_data=f"answer:{i}")]
      for i, option in enumerate(options)
  ]

  await query.edit_message_text(
      f"📚 Fan: {subject}\n"
      f"📝 Savol {index + 1}/{len(questions)}\n\n"
      f"{question}",
      reply_markup=InlineKeyboardMarkup(keyboard),
  )


def main():
  if not TOKEN:
    raise RuntimeError("BOT_TOKEN sozlanmagan!")

  keep_alive()
  loop = asyncio.new_event_loop()
  asyncio.set_event_loop(loop)

  app = Application.builder().token(TOKEN).build()
  app.add_handler(CommandHandler("start", start))
  app.add_handler(CallbackQueryHandler(button_handler))
  print("Zukko Makon bot ishga tushdi!")
  app.run_polling()


if __name__ == "__main__":
  main()

