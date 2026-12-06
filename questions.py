import math
import random

SUBJECTS = [
    "Matematika (4 000 000 savol)",
    "Fizika (4 000 000 savol)",
    "Kimyo (4 000 000 savol)",
    "Informatika (4 000 000 savol)",
    "IELTS & CEFR (4 000 000 savol)",
]

TOTAL_PER_SUBJECT = 4_000_000


def _opts(rng, ans, wrongs):
  arr = [str(ans)] + [str(w) for w in wrongs if str(w) != str(ans)]
  while len(arr) < 4:
    v = str(rng.randint(11, 9999))
    if v not in arr:
      arr.append(v)
  arr = arr[:4]
  rng.shuffle(arr)
  return arr, arr.index(str(ans))


def _math(qid):
    r = random.Random(f"m_{qid}")
    t = qid % 32
    a, b, c = r.randint(2, 9), r.randint(2, 7), r.randint(1, 15)

    if t == 0:
        ans = a**b + c
        return f"[#{qid:,}] log_{a}(x - {c}) = {b} tenglamani yeching.", *_opts(r, ans, [ans + c, a * b + c, a**b - c])
    elif t == 1:
        x, y = a * b, a * (b + 1)
        ans = math.gcd(x, y)
        return f"[#{qid:,}] EKUB({x}; {y}) ni toping.", *_opts(r, ans, [ans * 2, math.lcm(x, y), ans + 1])
    elif t == 2:
        ans = (9 - (a + b + 1) % 9) % 9
        return f"[#{qid:,}] {a}{b}*1 soni 9 ga bo'linishi uchun * o'rniga necha qo'yiladi?", *_opts(r, ans, [(ans + 3) % 10, (ans + 5) % 10, (ans + 7) % 10])
    elif t == 3:
        ans = b * (a + 1) + 1
        return f"[#{qid:,}] {b} + 1/{a+1} aralash sonini noto'g'ri kasrga aylantiring (suratni toping).", *_opts(r, ans, [b + a + 2, b * a + 1, ans + a])
    elif t == 4:
        son = a * 20
        ans = (son * 25) // 100
        return f"[#{qid:,}] {son} sonining 25% ini toping.", *_opts(r, ans, [ans + 5, ans * 2, son - ans])
    elif t == 5:
        x, y = a + 10, b
        ans = (x - y) * (x + y)
        return f"[#{qid:,}] Hisoblang: {x}² - {y}²", *_opts(r, ans, [(x - y)**2, x**2 + y**2, ans + 10])
    elif t == 6:
        x = a + 5
        ans = x + b
        return f"[#{qid:,}] x = {x} bo'lsa, (x² - {b**2}) / (x - {b}) ni toping.", *_opts(r, ans, [x - b, x**2 - b, ans + 3])
    elif t == 7:
        ans = a * b
        return f"[#{qid:,}] Hisoblang: √({a**2} · {b**2})", *_opts(r, ans, [a + b, a**2 * b, ans + 4])
    elif t == 8:
        return f"[#{qid:,}] sin²{a*5}° + cos²{a*5}° + tg45° ni hisoblang.", *_opts(r, 2, [1, 0, 3])
    elif t == 9:
        ans = b + 2
        return f"[#{qid:,}] log_{a}({a**b}) + log_{a}({a**2}) ni hisoblang.", *_opts(r, ans, [b * 2, b - 1, a])
    elif t == 10:
        rhs = a * c + b
        return f"[#{qid:,}] {a}x + {b} = {rhs} tenglamaning ildizini toping.", *_opts(r, c, [c + 2, c - 2, -c])
    elif t == 11:
        s, p = a + b, a * b
        ans = a**2 + b**2
        return f"[#{qid:,}] x² - {s}x + {p} = 0 ildizlari x₁, x₂ bo'lsa, x₁² + x₂² ni toping.", *_opts(r, ans, [s**2, ans + 2 * p, abs(ans - p) + 1])
    elif t == 12:
        k = b + 3
        ans = k**2 - a
        return f"[#{qid:,}] √(x + {a}) = {k} tenglamani yeching.", *_opts(r, ans, [k**2 + a, k - a, ans + 3])
    elif t == 13:
        ans = 2 * a
        return f"[#{qid:,}] |x - {a}| = {c} tenglama ildizlari yig'indisini toping.", *_opts(r, ans, [a + c, 0, 2 * c + 1])
    elif t == 14:
        rhs = a**(b + 1)
        return f"[#{qid:,}] {a}^(x + 1) = {rhs} tenglamani yeching.", *_opts(r, b, [b + 1, b + 2, b - 1])
    elif t == 15:
        s, d = c + a, c - a
        ans = c * a
        return f"[#{qid:,}] x + y = {s} va x - y = {d} bo'lsa, x·y ni toping.", *_opts(r, ans, [s * d, ans + 4, abs(ans - 3) + 1])
    elif t == 16:
        y = a + b + 1
        ans = y - a - 1
        return f"[#{qid:,}] (x - {a})(x - {y}) < 0 tengsizlikning nechta butun yechimi bor?", *_opts(r, ans, [y - a + 1, y - a, ans + 2])
    elif t == 17:
        return f"[#{qid:,}] f(x) = √(x - {c}) funksiyaning aniqlanish sohasini toping.", *_opts(r, f"[{c}; +∞)", [f"({c}; +∞)", f"(-∞; {c}]", f"(-∞; {c})"])
    elif t == 18:
        ans = a * b + c
        return f"[#{qid:,}] f(x) = {a}x + {c} bo'lsa, f({b}) ni toping.", *_opts(r, ans, [ans + a, ans - c, a + b + c])
    elif t == 19:
        n = b + 5
        ans = c + (n - 1) * a
        return f"[#{qid:,}] Arifmetik progressiyada a₁ = {c}, d = {a} bo'lsa, a_{n} ni toping.", *_opts(r, ans, [c + n * a, ans - a, c + (n + 1) * a])
    elif t == 20:
        ans = a * (2**(b - 1))
        return f"[#{qid:,}] Geometrik progressiyada b₁ = {a}, q = 2 bo'lsa, b_{b} ni toping.", *_opts(r, ans, [a * (2**b), ans * 2, a + (b - 1) * 2])
    elif t == 21:
        ans = 2 * a * b + c
        return f"[#{qid:,}] f(x) = {a}x² + {c}x + 5 bo'lsa, f'({b}) ni toping.", *_opts(r, ans, [a * b + c, 2 * a * b, ans + c])
    elif t == 22:
        return f"[#{qid:,}] f(x) = x² - {2*a}x + {c} funksiyaning ekstremum nuqtasini toping.", *_opts(r, a, [2 * a, -a, c + 10])
    elif t == 23:
        ans = a * (b**3)
        return f"[#{qid:,}] ∫₀^{b} ({3*a}x²) dx aniq integralni hisoblang.", *_opts(r, ans, [3 * a * (b**2), a * (b**2), ans + 4])
    elif t == 24:
        triples = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17)]
        x, y, z = triples[a % 4]
        ans = (x * y) // 2
        return f"[#{qid:,}] Kateti {x} sm, gipotenuzasi {z} sm bo'lgan to'g'ri burchakli uchburchak yuzini toping.", *_opts(r, ans, [(x * z) // 2, x * y, x + y + z])
    elif t == 25:
        x, y = a * 2, (a + 2) * 2
        ans = ((x + y) // 2) * b
        return f"[#{qid:,}] Asoslari {x} va {y}, balandligi {b} bo'lgan trapetsiya yuzini toping.", *_opts(r, ans, [(x + y) * b, (x + y) // 2, ans + b])
    elif t == 26:
        return f"[#{qid:,}] Radiusi {a} sm bo'lgan doira yuzini toping.", *_opts(r, f"{a**2}π", [f"{2*a}π", f"{a}π", f"{2*(a**2)}π"])
    elif t == 27:
        ans = a * b + c * 2
        return f"[#{qid:,}] a({a}; {c}) va b({b}; 2) vektorlarning skalyar ko'paytmasini toping.", *_opts(r, ans, [a * 2 + c * b, (a + b) * (c + 2), ans + 3])
    elif t == 28:
        ans = 6 * (a**2)
        return f"[#{qid:,}] Qirrasi {a} sm bo'lgan kubning to'la sirti yuzini toping.", *_opts(r, ans, [a**3, 4 * (a**2), 12 * a])
    elif t == 29:
        return f"[#{qid:,}] Radiusi {a} sm, balandligi {b} sm bo'lgan silindr hajmini toping.", *_opts(r, f"{(a**2)*b}π", [f"{2*a*b}π", f"{a*(b**2)}π", f"{3*(a**2)*b}π"])
    elif t == 30:
        ans = math.comb(a + 3, 2)
        return f"[#{qid:,}] {a + 3} nafar o'quvchidan 2 nafar navbatchini necha xil usulda tanlash mumkin?", *_opts(r, ans, [math.perm(a + 3, 2), (a + 3) * 2, ans + a])
    else:
        b2 = b + 1 if a == b else b
        jami = a + b2
        g = math.gcd(a, jami)
        ans = f"{a // g}/{jami // g}"
        w1 = f"{b2 // math.gcd(b2, jami)}/{jami // math.gcd(b2, jami)}"
        return f"[#{qid:,}] Qutida {a} ta oq va {b2} ta qora shar bor. Olingan 1 ta sharning oq bo'lish ehtimolini toping.", *_opts(r, ans, [w1, f"1/{a + b2 + 1}", f"{a}/{b2 + 1}"])


def _phys(qid):
  r = random.Random(f"p_{qid}")
  t = qid % 5
  if t == 0:
    m, v = r.randint(2, 100), r.randint(4, 70) * 2
    ans = (m * (v**2)) // 2
    q = (
        f"[#{qid:,}] Massasi {m} kg bo'lgan jism {v} m/s tezlik bilan"
        " harakatlanmoqda. Kinetik energiyasini (J) toping."
    )
    return (q, *_opts(r, ans, [m * v, m * (v**2), ans + 50]))
  if t == 1:
    u, r1, r2 = r.randint(12, 440), r.randint(2, 45), r.randint(3, 55)
    ans = round(u / (r1 + r2), 2)
    q = (
        f"[#{qid:,}] Ketma-ket ulangan R₁={r1} Om va R₂={r2} Om qarshiliklar"
        f" {u} V manbaga ulandi. Tok kuchini (A) toping."
    )
    return (
        q,
        *_opts(r, ans, [round(u / r1, 2), round(u / r2, 2), u * (r1 + r2)]),
    )
  if t == 2:
    h = r.randint(5, 250) * 5
    ans = round(math.sqrt(2 * 10 * h), 1)
    q = (
        f"[#{qid:,}] Jism {h} m balandlikdan erkin tushmoqda. Yerga urilish"
        " tezligini (m/s) toping (g=10 m/s²)."
    )
    return (q, *_opts(r, ans, [h // 10, round(ans * 2, 1), 10 * h]))
  if t == 3:
    f1, f2 = r.randint(10, 140), r.randint(10, 140)
    ans = round(math.sqrt(f1**2 + f2**2), 1)
    q = (
        f"[#{qid:,}] O'zaro 90° burchak ostida ta'sir etuvchi F₁={f1} N va"
        f" F₂={f2} N kuchlarning teng ta'sir etuvchisini (N) toping."
    )
    return (q, *_opts(r, ans, [f1 + f2, abs(f1 - f2), round(ans + 5, 1)]))
  q_c, b_i, v = r.randint(2, 70), r.randint(2, 35), r.randint(5, 80)
  ans = q_c * b_i * v
  q = (
      f"[#{qid:,}] {q_c} Kl zaryad {b_i} Tl magnit maydonga tik ravishda {v}"
      " m/s tezlik bilan kirdi. Lorens kuchini (N) toping."
  )
  return (q, *_opts(r, ans, [q_c * b_i, ans // 2, ans + 20]))


def _chem(qid):
  r = random.Random(f"c_{qid}")
  t = qid % 4
  if t == 0:
    n = r.randint(2, 90)
    ans = round(n * 22.4, 1)
    q = (
        f"[#{qid:,}] Normal sharoitda (n.sh.) {n} mol CO₂ gazi qancha hajmni"
        " (litr) egallaydi?"
    )
    return (q, *_opts(r, ans, [n * 44, round(n * 11.2, 1), ans + 22.4]))
  if t == 1:
    ms, mw = r.randint(10, 280), r.randint(120, 1400)
    ans = round((ms / (ms + mw)) * 100, 1)
    q = (
        f"[#{qid:,}] {ms} g tuz {mw} g suvda eritildi. Eritmadagi tuzning"
        " massa ulushini (%) toping."
    )
    return (
        q,
        *_opts(r, ans, [round((ms / mw) * 100, 1), ans + 5.0, ans - 2.5]),
    )
  if t == 2:
    nc = r.randint(1, 75)
    ans = nc * 56
    q = (
        f"[#{qid:,}] {nc * 100} g CaCO₃ to'liq parchalanganda necha gramm CaO"
        " hosil bo'ladi?"
    )
    return (q, *_opts(r, ans, [nc * 44, nc * 100, ans + 28]))
  na = r.randint(4, 85)
  ans = 2 * na + 2
  q = (
      f"[#{qid:,}] Tarkibida {na} ta uglerod atomi bo'lgan alkanda nechta"
      " vodorod atomi bo'ladi?"
  )
  return (q, *_opts(r, ans, [2 * na, 2 * na - 2, na + 2]))


def _info(qid):
  r = random.Random(f"i_{qid}")
  t = qid % 4
  if t == 0:
    num = r.randint(35, 511)
    ans = format(num, "b")
    q = (
        f"[#{qid:,}] O'nlik sanoq sistemasidagi {num} sonini ikkilik (2-lik)"
        " sanoq sistemasiga o'tkazing."
    )
    return (
        q,
        *_opts(
            r,
            ans,
            [format(num + 1, "b"), format(num - 2, "b"), format(num ^ 3, "b")],
        ),
    )
  if t == 1:
    kb = r.randint(2, 64)
    ans = kb * 1024
    q = (
        f"[#{qid:,}] {kb} Kilobayt (KB) axborot necha baytga (Byte) teng?"
    )
    return (q, *_opts(r, ans, [kb * 1000, kb * 8, kb * 512]))
  if t == 2:
    a, b = r.randint(15, 85), r.randint(3, 12)
    ans = (a // b) + (a % b)
    q = (
        f"[#{qid:,}] Python kodining natijasini toping:\na = {a}; b ="
        f" {b}\nprint((a // b) + (a % b))"
    )
    return (q, *_opts(r, ans, [round(a / b, 1), a // b, (a // b) * (a % b)]))
  num = r.randint(40, 999)
  ans = format(num, "X")
  q = (
      f"[#{qid:,}] O'nlik sanoq sistemasidagi {num} sonining o'n oltilik"
      " (16-lik) ko'rinishini toping."
  )
  return (
      q,
      *_opts(
          r,
          ans,
          [format(num + 1, "X"), format(num - 1, "X"), format(num, "o")],
      ),
  )


IELTS_DATA = [
    (
        "Had the company ___ the warning signs earlier, it could have averted"
        " the crisis.",
        ["heeded", "been heeded", "heeding", "to heed"],
    ),
    (
        "Scarcely ___ the podium when the protesters began chanting slogans.",
        [
            "had the minister reached",
            "the minister had reached",
            "did the minister reach",
            "reached the minister",
        ],
    ),
    (
        "The proliferation of misinformation online has ___ public trust in"
        " media.",
        ["eroded", "bolstered", "alleviated", "corroborated"],
    ),
    (
        "Not only ___ to submit the report on time, but he also fabricated"
        " data.",
        ["did he fail", "he failed", "failed he", "he did fail"],
    ),
    (
        "Her ___ grasp of macroeconomic theory impressed the entire committee.",
        ["comprehensive", "superficial", "erratic", "ambiguous"],
    ),
    (
        "By tomorrow morning, the hikers ___ in the cave for over 48 hours.",
        [
            "will have been trapped",
            "will be trapped",
            "are trapped",
            "have been trapped",
        ],
    ),
    (
        "The new legislation aims to ___ the adverse effects of deforestation.",
        ["mitigate", "exacerbate", "perpetuate", "instigate"],
    ),
    (
        "Were it not for the endowment, the research institute ___ years ago.",
        ["would have closed", "would close", "had closed", "will have closed"],
    ),
    (
        "His argument was so ___ that even his fiercest detractors conceded"
        " defeat.",
        ["cogent", "fallacious", "vacuous", "tenuous"],
    ),
    (
        "Little ___ that a simple accident would revolutionize modern"
        " medicine.",
        [
            "did Fleming realize",
            "Fleming realized",
            "realized Fleming",
            "Fleming did realize",
        ],
    ),
]


def _ielts(qid):
  r = random.Random(f"e_{qid}")
  text, raw = IELTS_DATA[qid % len(IELTS_DATA)]
  correct = raw[0]
  opts = list(raw)
  r.shuffle(opts)
  return (f"[#{qid:,}] {text}", opts, opts.index(correct))


def generate_40_questions(subject):
  ids = random.sample(range(1, TOTAL_PER_SUBJECT + 1), 40)
  res = []
  for qid in ids:
    if "Matematika" in subject:
      res.append(_math(qid))
    elif "Fizika" in subject:
      res.append(_phys(qid))
    elif "Kimyo" in subject:
      res.append(_chem(qid))
    elif "Informatika" in subject:
      res.append(_info(qid))
    else:
      res.append(_ielts(qid))
  return res

