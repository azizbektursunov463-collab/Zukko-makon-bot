import asyncio, logging, math, os, random
from threading import Thread
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.getenv("BOT_TOKEN")
web = Flask("")

@web.route("/")
def home():
    return "OK"

def keep_alive():
    t = Thread(target=lambda: web.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080))))
    t.daemon = True
    t.start()

SUBS = ["Matematika", "Fizika", "Kimyo", "Informatika", "IELTS & CEFR"]
POOL = 4_000_000

def opts(r, ans, w1, w2, w3):
    arr = list(dict.fromkeys([str(ans), str(w1), str(w2), str(w3)]))
    while len(arr) < 4:
        v = str(r.randint(11, 999))
        if v not in arr:
            arr.append(v)
    r.shuffle(arr)
    return arr, arr.index(str(ans))

def q_math(qid):
    r = random.Random(f"m_{qid}")
    if qid % 2 == 0:
        a, b, c = r.randint(2, 9), r.randint(2, 5), r.randint(1, 90)
        return (f"Tenglamani yeching: log_{a}(x - {c}) = {b}", *opts(r, a**b + c, a**b + 2*c, a*b + c, a**b))
    s, p = r.randint(5, 22), r.randint(2, 18)
    return (f"x² - {s}x + {p} = 0 ildizlari x₁, x₂ bo'lsa, x₁³ + x₂³ ni toping.", *opts(r, s**3 - 3*p*s, s**3 + 3*p*s, s**2 - 2*p, s*p))

def q_phys(qid):
    r = random.Random(f"p_{qid}")
    if qid % 2 == 0:
        m, v = r.randint(2, 100), r.randint(4, 70) * 2
        return (f"Massasi {m} kg jism {v} m/s tezlik bilan harakatlanmoqda. Kinetik energiyani (J) toping.", *opts(r, (m*v*v)//2, m*v, m*v*v, m+v))
    h = r.randint(5, 250) * 5
    ans = round(math.sqrt(20 * h), 1)
    return (f"Jism {h} m balandlikdan erkin tushmoqda. Yerga urilish tezligini (m/s) toping (g=10).", *opts(r, ans, h//10, round(ans*2, 1), 10*h))

def q_chem(qid):
    r = random.Random(f"c_{qid}")
    if qid % 2 == 0:
        n = r.randint(2, 90)
        return (f"Normal sharoitda {n} mol CO₂ gazi qancha hajmni (litr) egallaydi?", *opts(r, round(n*22.4, 1), n*44, round(n*11.2, 1), n*20))
    na = r.randint(4, 85)
    return (f"Tarkibida {na} ta uglerod atomi bo'lgan alkanda nechta vodorod atomi bor?", *opts(r, 2*na + 2, 2*na, 2*na - 2, na + 2))

def q_info(qid):
    r = random.Random(f"i_{qid}")
    if qid % 2 == 0:
        num = r.randint(35, 511)
        return (f"O'nlikdagi {num} sonini ikkilik (2-lik) sanoq sistemasiga o'tkazing.", *opts(r, format(num, "b"), format(num+1, "b"), format(num-2, "b"), format(num^3, "b")))
    kb = r.randint(2, 64)
    return (f"{kb} Kilobayt (KB) axborot necha baytga (Byte) teng?", *opts(r, kb*1024, kb*1000, kb*8, kb*512))

IELTS = [
    ("Had the company ___ the warning signs earlier, it could have averted the crisis.", ["heeded", "been heeded", "heeding", "to heed"]),
    ("Scarcely ___ the podium when the protesters began chanting slogans.", ["had the minister reached", "the minister had reached", "did the minister reach", "reached the minister"]),
    ("The proliferation of misinformation online has ___ public trust in media.", ["eroded", "bolstered", "alleviated", "corroborated"]),
    ("Not only ___ to submit the report on time, but he also fabricated data.", ["did he fail", "he failed", "failed he", "he did fail"]),
    ("Her ___ grasp of macroeconomic theory impressed the entire committee.", ["comprehensive", "superficial", "erratic", "ambiguous"]),
]

def q_ielts(qid):
    r = random.Random(f"e_{qid}")
    text, raw = IELTS[qid % len(IELTS)]
    o = list(raw)
    r.shuffle(o)
    return (text, o, o.index(raw[0]))

def gen_40(idx):
    funcs = [q_math, q_phys, q_chem, q_info, q_ielts]
    return [funcs[idx](qid) for qid in random.sample(range(1, POOL + 1), 40)]

def menu_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton(f"🎯 {s}", callback_data=f"s:{i}")] for i, s in enumerate(SUBS)])

def get_cert(idx, pts):
    if idx == 4:
        if pts >= 92.5: return "C2 / IELTS 8.5 - 9.0"
        if pts >= 82.5: return "C1 / IELTS 7.0 - 8.0"
        if pts >= 67.5: return "B2 / IELTS 5.5 - 6.5"
        if pts >= 50.0: return "B1 / IELTS 4.5 - 5.0"
        return "A2 / IELTS 4.0 dan past"
    if pts >= 86.0: return "A+ (100% imtiyozli sertifikat)"
    if pts >= 70.0: return "A (Yuqori daraja)"
    if pts >= 65.0: return "B+ (Yaxshi daraja)"
    if pts >= 60.0: return "B (Sertifikat darajasi)"
    if pts >= 50.0: return "C+ (O'rta daraja)"
    if pts >= 46.0: return "C (Boshlang'ich daraja)"
    return "Sertifikat uchun ball yetmadi (kamida 46 ball kerak)"

async def start(u: Update, c: ContextTypes.DEFAULT_TYPE):
    await u.message.reply_text("🎓 ZUKKO MAKON — SERTIFIKAT TESTI\n\n• 40 ta savol (har biri 2.5 ball, jami 100 ball).\n• 40-savoldan keyin sertifikat darajangiz chiqadi.\n\n👇 Fanni tanlang:", reply_markup=menu_kb())

async def click(u: Update, c: ContextTypes.DEFAULT_TYPE):
    q = u.callback_query
    await q.answer()
    d = q.data
    if d.startswith("s:"):
        idx = int(d.split(":")[1])
        c.user_data.update({"idx": idx, "qs": gen_40(idx), "step": 0, "ok": 0})
        await send_q(q, c)
    elif d.startswith("a:"):
        sel = int(d.split(":")[1])
        qs, step = c.user_data["qs"], c.user_data["step"]
        if sel == qs[step][2]:
            c.user_data["ok"] += 1
        c.user_data["step"] += 1
        await send_q(q, c)
    elif d == "m":
        await q.edit_message_text("📚 Fanni tanlang:", reply_markup=menu_kb())

async def send_q(q, c):
    idx, qs, step, ok = c.user_data["idx"], c.user_data["qs"], c.user_data["step"], c.user_data["ok"]
    if step >= 40:
        pts = round(ok * 2.5, 1)
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("🔄 Qayta ishlash", callback_data=f"s:{idx}")], [InlineKeyboardButton("🏠 Bosh menyu", callback_data="m")]])
        await q.edit_message_text(f"🏆 YAKUNIY NATIJA!\n\n📚 Fan: {SUBS[idx]}\n✅ To'g'ri: {ok} / 40\n💎 Ball: {pts} / 100\n🎖 Daraja: {get_cert(idx, pts)}", reply_markup=kb)
        return
    text, o, _ = qs[step]
    kb = InlineKeyboardMarkup([[InlineKeyboardButton(x, callback_data=f"a:{i}")] for i, x in enumerate(o)])
    await q.edit_message_text(f"📚 {SUBS[idx]}\n📝 Savol: {step + 1} / 40\n\n{text}", reply_markup=kb)

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN yo'q!")
    keep_alive()
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(click))
    app.run_polling()

if __name__ == "__main__":
    main()
