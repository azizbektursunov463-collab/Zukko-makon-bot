import asyncio
import logging
import math
import os
import random
from threading import Thread
from flask import Flask
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CallbackQueryHandler, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.getenv("BOT_TOKEN")
web_app = Flask("")


@web_app.route("/")
def home():
    return "Zukko Makon bot ishlamoqda!"


def keep_alive():
    t = Thread(target=lambda: web_app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080))))
    t.daemon = True
    t.start()


SUBJECTS = ["Matematika", "Fizika", "Kimyo", "Informatika", "IELTS & CEFR"]
TOTAL_POOL = 4_000_000


def _opts(r, ans, wrongs):
    arr = [str(ans)] + [str(w) for w in wrongs if str(w) != str(ans)]
    while len(arr) < 4:
        v = str(r.randint(11, 999))
        if v not in arr:
            arr.append(v)
    arr = arr[:4]
    r.shuffle(arr)
    return arr, arr.index(str(ans))


def _math(qid):
    r = random.Random(f"m_{qid}")
    t = qid % 6
    if t == 0:
        a, b, c = r.randint(2, 9), r.randint(2, 5), r.randint(1, 90)
        ans = a**b + c
        return (f"Logarifmik tenglamani yeching: log_{a}(x - {c}) = {b}", *_opts(r, ans, [ans + c, a * b + c, ans - 2]))
    if t == 1:
        k, m, lim = r.randint(2, 15), r.randint(1, 12), r.randint(2, 7)
        ans = k * (lim**3) + m * (lim**2)
        return (f"Aniq integralni hisoblang: ∫₀^{lim} ({3*k}x² + {2*m}x) dx", *_opts(r, ans, [ans + lim, ans - k, 3 * k * lim + 2 * m]))
    if t == 2:
        a1, d, n = r.randint(-40, 80), r.randint(3, 22), r.randint(15, 70)
        ans = ((2 * a1 + (n - 1) * d) * n) // 2
        return (f"Arifmetik progressiyada a₁={a1}, d={d} bo'lsa, dastlabki {n} ta had yig'indisini toping.", *_opts(r, ans, [ans + d, ans - n, a1 + (n - 1) * d]))
    if t == 3:
        s, p = r.randint(5, 22), r.randint(2, 18)
        ans = s**3 - 3 * p * s
        return (f"x² - {s}x + {p} = 0 tenglama ildizlari x₁, x₂ bo'lsa, x₁³ + x₂³ ni toping.", *_opts(r, ans, [s**3 + 3 * p * s, s**2 - 2 * p, ans + 10]))
    if t == 4:
        a, b, x0 = r.randint(2, 11), r.randint(3, 18), r.randint(2, 9)
        ans = 3 * a * (x0**2) - 2 * b * x0
        return (f"f(x) = {a}x³ - {b}x² + 19 funksiyaning x₀ = {x0} nuqtadagi hosilasini toping.", *_opts(r, ans, [ans + 2 * b, a * (x0**3) - b * (x0**2), ans - 6]))
    n, k = r.randint(8, 22), r.randint(3, 6)
    ans = math.comb(n, k)
    return (f"{n} nafar o'quvchidan olimpiada uchun {k} kishilik jamoani necha xil usulda tuzish mumkin?", *_opts(r, ans, [math.perm(n, k), ans + n, ans - k]))


def _phys(qid):
    r = random.Random(f"p_{qid}")
    t = qid % 5
    if t == 0:
        m, v = r.randint(2, 100), r.randint(4, 70) * 2
        ans = (m * (v**2)) // 2
        return (f"Massasi {m} kg bo'lgan jism {v} m/s tezlik bilan harakatlanmoqda. Kinetik energiyasini (J) toping.", *_opts(r, ans, [m * v, m * (v**2), ans + 50]))
    if t == 1:
        u, r1, r2 = r.randint(12, 440), r.randint(2, 45), r.randint(3, 55)
        ans = round(u / (r1 + r2), 2)
        return (f"Ketma-ket ulangan R₁={r1} Om va R₂={r2} Om qarshiliklar {u} V manbaga ulandi. Tok kuchini (A) toping.", *_opts(r, ans, [round(u / r1, 2), round(u / r2, 2), u * (r1 + r2)]))
    if t == 2:
        h = r.randint(5, 250) * 5
        ans = round(math.sqrt(2 * 10 * h), 1)
        return (f"Jism {h} m balandlikdan erkin tushmoqda. Yerga urilish tezligini (m/s) toping (g=10 m/s²).", *_opts(r, ans, [h // 10, round(ans * 2, 1), 10 * h]))
    if t == 3:
        f1, f2 = r.randint(10, 140), r.randint(10, 140)
        ans = round(math.sqrt(f1**2 + f2**2), 1)
        return (f"O'zaro 90° burchak ostida ta'sir etuvchi F₁={f1} N va F₂={f2} N kuchlarning teng ta'sir etuvchisini (N) toping.", *_opts(r, ans, [f1 + f2, abs(f1 - f2), round(ans + 5, 1)]))
    qc, bi, v = r.randint(2, 70), r.randint(2, 35), r.randint(5, 80)
    ans = qc * bi * v
    return (f"{qc} Kl zaryad {bi} Tl magnit maydonga tik ravishda {v} m/s tezlik bilan kirdi. Lorens kuchini (N) toping.", *_opts(r, ans, [qc * bi, ans // 2, ans + 20]))


def _chem(qid):
    r = random.Random(f"c_{qid}")
    t = qid % 4
    if t == 0:
        n = r.randint(2, 90)
        ans = round(n * 22.4, 1)
        return (f"Normal sharoitda (n.sh.) {n} mol CO₂ gazi qancha hajmni (litr) egallaydi?", *_opts(r, ans, [n * 44, round(n * 11.2, 1), ans + 22.4]))
    if t == 1:
        ms, mw = r.randint(10, 280), r.randint(120, 1400)
        ans = round((ms / (ms + mw)) * 100, 1)
        return (f"{ms} g tuz {mw} g suvda eritildi. Eritmadagi tuzning massa ulushini (%) toping.", *_opts(r, ans, [round((ms / mw) * 100, 1), ans + 5.0, ans - 2.5]))
    if t == 2:
        nc = r.randint(1, 75)
        ans = nc * 56
        return (f"{nc * 100} g CaCO₃ to'liq parchalanganda necha gramm CaO hosil bo'ladi?", *_opts(r, ans, [nc * 44, nc * 100, ans + 28]))
    na = r.randint(4, 85)
    ans = 2 * na + 2
    return (f"Tarkibida {na} ta uglerod atomi bo'lgan alkanda nechta vodorod atomi bo'ladi?", *_opts(r, ans, [2 * na, 2 * na - 2, na + 2]))


def _info(qid):
    r = random.Random(f"i_{qid}")
    t = qid % 4
    if t == 0:
        num = r.randint(35, 511)
        ans = format(num, "b")
        return (f"O'nlik sanoq sistemasidagi {num} sonini ikkilik (2-lik) sanoq sistemasiga o'tkazing.", *_opts(r, ans, [format(num + 1, "b"), format(num - 2, "b"), format(num ^ 3, "b")]))
    if t == 1:
        kb = r.randint(2, 64)
        ans = kb * 1024
        return (f"{kb} Kilobayt (KB) axborot necha baytga (Byte) teng?", *_opts(r, ans, [kb * 1000, kb * 8, kb * 512]))
    if t == 2:
        a, b = r.randint(15, 85), r.randint(3, 12)
        ans = (a // b) + (a % b)
        return (f"Python kodining natijasini toping:\na = {a}; b = {b}\nprint((a // b) + (a % b))", *_opts(r, ans, [round(a / b, 1), a // b, (a // b) * (a % b)]))
    num = r.randint(40, 999)
    ans = format(num, "X")
    return (f"O'nlik sanoq sistemasidagi {num} sonining o'n oltilik (16-lik) ko'rinishini toping.", *_opts(r, ans, [format(num + 1, "X"), format(num - 1, "X"), format(num, "o")]))


IELTS_DATA = [
    ("Had the company ___ the warning signs earlier, it could have averted the crisis.", ["heeded", "been heeded", "heeding", "to heed"]),
    ("Scarcely ___ the podium when the protesters began chanting slogans.", ["had the minister reached", "the minister had reached", "did the minister reach", "reached the minister"]),
    ("The proliferation of misinformation online has ___ public trust in media.", ["eroded", "bolstered", "alleviated", "corroborated"]),
    ("Not only ___ to submit the report on time, but he also fabricated data.", ["did he fail", "he failed", "failed he", "he did fail"]),
    ("Her ___ grasp of macroeconomic theory impressed the entire committee.", ["comprehensive", "superficial", "erratic", "ambiguous"]),
    ("By tomorrow morning, the hikers ___ in the cave for over 48 hours.", ["will have been trapped", "will be trapped", "are trapped", "have been trapped"]),
    ("The new legislation aims to ___ the adverse effects of deforestation.", ["mitigate", "exacerbate", "perpetuate", "instigate"]),
    ("Were it not for the endowment, the research institute ___ years ago.", ["would have closed", "would close", "had closed", "will have closed"]),
    ("His argument was so ___ that even his fiercest detractors conceded defeat.", ["cogent", "fallacious", "vacuous", "tenuous"]),
    ("Little ___ that a simple accident would revolutionize modern medicine.", ["did Fleming realize", "Fleming realized", "realized Fleming", "Fleming did realize"]),
]


def _ielts(qid):
    r = random.Random(f"e_{qid}")
    text, raw = IELTS_DATA[qid % len(IELTS_DATA)]
    opts = list(raw)
    r.shuffle(opts)
    return (text, opts, opts.index(raw[0]))


def gen_40(idx):
    ids = random.sample(range(1, TOTAL_POOL + 1), 40)
    funcs = [_math, _phys, _chem, _info, _ielts]
    return [funcs[idx](qid) for qid in ids]


def menu_kb():
    return InlineKeyboardMarkup([[InlineKeyboardButton(f"🎯 {s}", callback_data=f"s:{i}")] for i, s in enumerate(SUBJECTS)])


def cert_level(idx, pts):
    if idx == 4:
        if pts >= 92.5:
            return "C2 / IELTS 8.5 - 9.0 (Expert)"
        if pts >= 82.5:
            return "C1 / IELTS 7.0 - 8.0 (Advanced)"
        if pts >= 67.5:
            return "B2 / IELTS 5.5 - 6.5 (Upper-Intermediate)"
        if pts >= 50.0:
            return "B1 / IELTS 4.5 - 5.0 (Intermediate)"
        return "A2 / IELTS 4.0 dan past (Sertifikat darajasiga yetmadi)"
    if pts >= 86.0:
        return "A+ (100% imtiyozli Milliy Sertifikat)"
    if pts >= 70.0:
        return "A (Yuqori darajali Milliy Sertifikat)"
    if pts >= 65.0:
        return "B+ (Yaxshi darajali Milliy Sertifikat)"
    if pts >= 60.0:
        return "B (Milliy Sertifikat darajasi)"
    if pts >= 50.0:
        return "C+ (O'rta daraja)"
    if pts >= 46.0:
        return "C (Boshlang'ich sertifikat darajasi)"
    return "Sertifikat uchun yetarli ball to'planmadi (kamida 46.0 ball kerak)"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "🎓 ZUKKO MAKON — SERTIFIKAT TEST PLATFORMASI\n\n"
        "📌 Qoidalar:\n"
        "• Har bir fanda ketma-ket 40 ta savol beriladi.\n"
        "• Har bir to'g'ri javob 2.5 ball (Maksimal: 100 ball).\n"
        "• 40 ta savol yakunlangach, umumiy ball va Sertifikat darajangiz e'lon qilinadi.\n\n"
        "👇 Yo'nalishni tanlang:"
    )
    await update.message.reply_text(text, reply_markup=menu_kb())


async def on_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()
    d = q.data
    if d.startswith("s:"):
        idx = int(d.split(":")[1])
        context.user_data["idx"] = idx
        context.user_data["qs"] = gen_40(idx)
        context.user_data["step"] = 0
        context.user_data["ok"] = 0
        await send_q(q, context)
    elif d.startswith("a:"):

