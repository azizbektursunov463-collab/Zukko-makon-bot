import asyncio
import logging
import os
from threading import Thread
from flask import Flask
from questions import SUBJECTS, generate_40_questions
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

logging.basicConfig(level=logging.INFO)
TOKEN = os.getenv("BOT_TOKEN")

web_app = Flask("")


@web_app.route("/")
def home():
  return "Zukko Makon — 100 ballik Sertifikat Test Platformasi ishlamoqda!"


def run_web():
  port = int(os.environ.get("PORT", 8080))
  web_app.run(host="0.0.0.0", port=port)


def keep_alive():
  t = Thread(target=run_web)
  t.daemon = True
  t.start()


def subjects_keyboard():
  buttons = [
      [InlineKeyboardButton(f"🎯 {name}", callback_data="subject:" + name)]
      for name in SUBJECTS
  ]
  return InlineKeyboardMarkup(buttons)


def get_certificate_level(subject, score_points):
  if "IELTS" in subject:
    if score_points >= 92.5:
      return "C2 / IELTS 8.5 - 9.0 (Expert)"
    elif score_points >= 82.5:
      return "C1 / IELTS 7.0 - 8.0 (Advanced)"
    elif score_points >= 67.5:
      return "B2 / IELTS 5.5 - 6.5 (Upper-Intermediate)"
    elif score_points >= 50.0:
      return "B1 / IELTS 4.5 - 5.0 (Intermediate)"
    else:
      return "A2 / IELTS 4.0 dan past (Sertifikat darajasiga yetmadi)"
  else:
    if score_points >= 86.0:
      return "A+ (100% imtiyozli Milliy Sertifikat)"
    elif score_points >= 70.0:
      return "A (Yuqori darajali Milliy Sertifikat)"
    elif score_points >= 65.0:
      return "B+ (Yaxshi darajali Milliy Sertifikat)"
    elif score_points >= 60.0:
      return "B (Milliy Sertifikat darajasi)"
    elif score_points >= 50.0:
      return "C+ (O'rta daraja)"
    elif score_points >= 46.0:
      return "C (Boshlang'ich sertifikat darajasi)"
    else:
      return "Sertifikat uchun yetarli ball to'planmadi (kamida 46.0 ball kerak)"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
  text = (
      "🎓 **ZUKKO MAKON — MILLIY SERTIFIKAT VA IELTS TEST TIZIMI**\n\n"
      "📌 **Qoidalar:**\n"
      "• Har bir fanda **4 000 000 ta** qiyin savollar bazasi mavjud.\n"
      "• Har bir imtihonda **40 ta savol** beriladi.\n"
      "• Har bir to'g'ri javob **2.5 ball** (Maksimal: **100 ball**).\n"
      "• Yakunda **Sertifikat darajangiz** aniqlanadi.\n\n"
      "👇 Yo'nalishni tanlang:"
  )
  await update.message.reply_text(
      text, reply_markup=subjects_keyboard(), parse_mode="Markdown"
  )


async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
  query = update.callback_query
  await query.answer()
  data = query.data

  if data.startswith("subject:"):
    subject = data.split(":", 1)[1]
    selected_questions = generate_40_questions(subject)

    context.user_data["subject"] = subject
    context.user_data["quiz_questions"] = selected_questions
    context.user_data["question"] = 0
    context.user_data["correct_count"] = 0
    await show_question(query, context)

  elif data.startswith("answer:"):
    selected = int(data.split(":")[1])
    questions = context.user_data["quiz_questions"]
    index = context.user_data["question"]
    question = questions[index]

    if selected == question[2]:
      context.user_data["correct_count"] += 1

    context.user_data["question"] += 1
    await show_question(query, context)

  elif data == "menu":
    await query.edit_message_text(
        "📚 Yangi yo'nalishni tanlang:", reply_markup=subjects_keyboard()
    )


async def show_question(query, context):
  subject = context.user_data["subject"]
  index = context.user_data["question"]
  questions = context.user_data["quiz_questions"]

  if index >= len(questions):
    correct_count = context.user_data["correct_count"]
    total = len(questions)
    score_points = round(correct_count * 2.5, 1)
    cert_level = get_certificate_level(subject, score_points)

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🔄 Yangi 40 ta savol ishlash",
                callback_data=f"subject:{subject}",
            )
        ],
        [InlineKeyboardButton("🏠 Bosh menyu", callback_data="menu")],
    ])

    await query.edit_message_text(
        f"🏆 **SERTIFIKAT IMTIHONI YAKUNLANDI!**\n\n"
        f"📚 Fan: **{subject}**\n"
        f"✅ To'g'ri javoblar: **{correct_count} / {total}**\n"
        f"💎 To'plangan ball: **{score_points} / 100 ball**\n"
        f"🎖 Daraja: **{cert_level}**",
        reply_markup=keyboard,
        parse_mode="Markdown",
    )
    return

  question, options, correct = questions[index]
  current_points = round(context.user_data["correct_count"] * 2.5, 1)

  keyboard = [
      [InlineKeyboardButton(option, callback_data=f"answer:{i}")]
      for i, option in enumerate(options)
  ]

  await query.edit_message_text(
      f"📚 **{subject}**\n"
      f"📝 Savol: **{index + 1} / 40**  |  💎 Ball: **{current_points}**\n\n"
      f"{question}",
      reply_markup=InlineKeyboardMarkup(keyboard),
      parse_mode="Markdown",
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

