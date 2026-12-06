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
  t = qid % 6
  if t == 0:
    a, b, c = r.randint(2, 9), r.randint(2, 5), r.randint(1, 90)
    ans = a**b + c
    q = f"[#{qid:,}] Logarifmik tenglamani yeching: log_{a}(x - {c}) = {b}"
    return (q, *_opts(r, ans, [ans + c, a * b + c, ans - 2]))
  if t == 1:
    k, m, lim = r.randint(2, 15), r.randint(1, 12), r.randint(2, 7)
    ans = k * (lim**3) + m * (lim**2)
    q = (
        f"[#{qid:,}] Aniq integralni hisoblang: ∫₀^{lim} ({3*k}x² + {2*m}x) dx"
    )
    return (q, *_opts(r, ans, [ans + lim, ans - k, 3 * k * lim + 2 * m]))
  if t == 2:
    a1, d, n = r.randint(-40, 80), r.randint(3, 22), r.randint(15, 70)
    ans = ((2 * a1 + (n - 1) * d) * n) // 2
    q = (
        f"[#{qid:,}] Arifmetik progressiyada a₁={a1}, d={d} bo'lsa, dastlabki"
        f" {n} ta had yig'indisini toping."
    )
    return (q, *_opts(r, ans, [ans + d, ans - n, a1 + (n - 1) * d]))
  if t == 3:
    s, p = r.randint(5, 22), r.randint(2, 18)
    ans = s**3 - 3 * p * s
    q = (
        f"[#{qid:,}] x² - {s}x + {p} = 0 tenglama ildizlari x₁, x₂ bo'lsa, x₁³"
        " + x₂³ ni toping."
    )
    return (q, *_opts(r, ans, [s**3 + 3 * p * s, s**2 - 2 * p, ans + 10]))
  if t == 4:
    a, b, x0 = r.randint(2, 11), r.randint(3, 18), r.randint(2, 9)
    ans = 3 * a * (x0**2) - 2 * b * x0
    q = (
        f"[#{qid:,}] f(x) = {a}x³ - {b}x² + 19 funksiyaning x₀ = {x0}"
        " nuqtadagi hosilasini toping."
    )
    return (q, *_opts(r, ans, [ans + 2 * b, a * (x0**3) - b * (x0**2), ans - 6]))
  n, k = r.randint(8, 22), r.randint(3, 6)
  ans = math.comb(n, k)
  q = (
      f"[#{qid:,}] {n} nafar o'quvchidan olimpiada uchun {k} kishilik jamoani"
      " necha xil usulda tuzish mumkin?"
  )
  return (q, *_opts(r, ans, [math.perm(n, k), ans + n, ans - k]))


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

