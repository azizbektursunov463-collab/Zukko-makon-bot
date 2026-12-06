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

def _make_options(rng, correct_val, wrong_vals):
    options = [str(correct_val), str(wrong_vals[0]), str(wrong_vals[1]), str(wrong_vals[2])]
    unique_opts = []
    for o in options:
        if o not in unique_opts:
            unique_opts.append(o)
    while len(unique_opts) < 4:
        unique_opts.append(str(rng.randint(10, 9999)))
    rng.shuffle(unique_opts)
    return unique_opts, unique_opts.index(str(correct_val))

def get_math_by_id(qid):
    rng = random.Random(f"math_{qid}")
    q_type = qid % 10
    if q_type == 1:
        a = rng.randint(2, 11)
        b = rng.randint(2, 6)
        c = rng.randint(1, 150)
        ans = a**b + c
        q = f"[Savol #{qid:,} / 4,000,000] Logarifmik tenglamani yeching: log_{a}(x - {c}) = {b}"
        opts, idx = _make_options(rng, ans, [ans + c, a * b + c, ans - 2])
    elif q_type == 2:
        k = rng.randint(2, 18)
        m = rng.randint(1, 15)
        limit = rng.randint(2, 8)
        ans = k * (limit**3) + m * (limit**2)
        q = f"[Savol #{qid:,} / 4,000,000] Aniq integralni hisoblang: ∫₀^{limit} ({3*k}x² + {2*m}x) dx"
        opts, idx = _make_options(rng, ans, [ans + limit, ans - k, 3 * k * limit + 2 * m])
    elif q_type == 3:
        a1 = rng.randint(-50, 90)
        d = rng.randint(3, 25)
        n = rng.randint(15, 80)
        ans = ((2 * a1 + (n - 1) * d) * n) // 2
        q = f"[Savol #{qid:,} / 4,000,000] Arifmetik progressiyada a₁ = {a1}, d = {d} bo'lsa, dastlabki {n} ta had yig'indisini toping."
        opts, idx = _make_options(rng, ans, [ans + d, ans - n, a1 + (n - 1) * d])
    elif q_type == 4:
        s = rng.randint(5, 25)
        p = rng.randint(2, 20)
        ans = s**3 - 3 * p * s
        q = f"[Savol #{qid:,} / 4,000,000] x² - {s}x + {p} = 0 tenglama ildizlari x₁ va x₂ bo'lsa, x₁³ + x₂³ ni toping."
        opts, idx = _make_options(rng, ans, [s**3 + 3 * p * s, s**2 - 2 * p, ans + 10])
    elif q_type == 5:
        a = rng.randint(2, 12)
        b = rng.randint(3, 20)
        x0 = rng.randint(2, 10)
        ans = 3 * a * (x0**2) - 2 * b * x0
        q = f"[Savol #{qid:,} / 4,000,000] f(x) = {a}x³ - {b}x² + {qid % 100} funksiyaning x₀ = {x0} nuqtadagi hosilasini toping."
        opts, idx = _make_options(rng, ans, [ans + 2 * b, a * (x0**3) - b * (x0**2), ans - 6])
    elif q_type == 6:
        n = rng.randint(8, 25)
        k = rng.randint(3, 6)
        ans = math.comb(n, k)
        q = f"[Savol #{qid:,} / 4,000,000] {n} nafar o'quvchidan olimpiada uchun {k} kishilik jamoani necha xil usulda tuzish mumkin?"
        opts, idx = _make_options(rng, ans, [math.perm(n, k), ans + n, ans - k])
    elif q_type == 7:
        k = rng.randint(2, 10)
        b1 = rng.randint(10, 150) * (k - 1)
        ans = b1 * k // (k - 1)
        q = f"[Savol #{qid:,} / 4,000,000] Cheksiz kamayuvchi geometrik progressiyada b₁ = {b1} va q = 1/{k} bo'lsa, yig'indisini toping."
        opts, idx = _make_options(rng, ans, [b1 * k, ans + b1, ans - 10])
    elif q_type == 8:
        base = rng.randint(2, 6)
        p = rng.randint(3, 8)
        k = rng.randint(2, 15)
        ans = p + k
        q = f"[Savol #{qid:,} / 4,000,000] Tenglamani yeching: {base}^(2x - {2*k}) = {base**(2*p)}"
        opts, idx = _make_options(rng, ans, [p - k, 2 * p + k, ans + 1])
    elif q_type == 9:
        r = rng.randint(3, 25)
        h = rng.randint(3, 35) * 3
        ans = (r**2) * (h // 3)
        q = f"[Savol #{qid:,} / 4,000,000] Konus asosining radiusi R = {r} sm, balandligi H = {h} sm. Konus hajmini (V/π) toping."
        opts, idx = _make_options(rng, ans, [(r**2) * h, 2 * r * h, ans + r])
    else:
        a = rng.randint(2, 12)
        b = rng.randint(3, 40)
        c = rng.randint(10, 90)
        ans = round((c + b) / a + (b - c) / a, 2)
        q = f"[Savol #{qid:,} / 4,000,000] |{a}x - {b}| = {c} tenglama ildizlari yig'indisini toping."
        opts, idx = _make_options(rng, ans, [round((c + b) / a, 2), b, 0])
    return (q, opts, idx)

def get_physics_by_id(qid):
    rng = random.Random(f"phys_{qid}")
    q_type = qid % 8
    if q_type == 1:
        m = rng.randint(2, 120)
        v = rng.randint(4, 80) * 2
        ans = (m * (v**2)) // 2
        q = f"[Savol #{qid:,} / 4,000,000] Massasi {m} kg bo'lgan jism {v} m/s tezlik bilan harakatlanmoqda. Kinetik energiyasini (J) toping."
        opts, idx = _make_options(rng, ans, [m * v, m * (v**2), ans + 50])
    elif q_type == 2:
        u = rng.randint(12, 480)
        r1 = rng.randint(2, 50)
        r2 = rng.randint(3, 60)
        ans = round(u / (r1 + r2), 2)
        q = f"[Savol #{qid:,} / 4,000,000] Ketma-ket ulangan R₁ = {r1} Om va R₂ = {r2} Om qarshiliklar {u} V manbaga ulandi. Tok kuchini (A) toping."
        opts, idx = _make_options(rng, ans, [round(u / r1, 2), round(u / r2, 2), u * (r1 + r2)])
    elif q_type == 3:
        h = rng.randint(5, 300) * 5
        ans = round(math.sqrt(2 * 10 * h), 1)
        q = f"[Savol #{qid:,} / 4,000,000] Jism {h} m balandlikdan erkin tushmoqda. Yerga urilish tezligini (m/s) toping (g = 10 m/s²)."
        opts, idx = _make_options(rng, ans, [h // 10, round(ans * 2, 1), 10 * h])
    elif q_type == 4:
        p = rng.randint(100, 950) * 1000
        v1 = rng.randint(2, 15)
        v2 = rng.randint(16, 50)
        ans = (p * (v2 - v1)) // 1000
        q = f"[Savol #{qid:,} / 4,000,000] O'zgarmas {p // 1000} kPa bosimda gaz hajmi {v1} m³ dan {v2} m³ gacha kengaydi. Gaz ishini (kJ) toping."
        opts, idx = _make_options(rng, ans, [(p * v2) // 1000, (p * (v2 + v1)) // 1000, ans + 100])
    elif q_type == 5:
        f1 = rng.randint(10, 150)
        f2 = rng.randint(10, 150)
        ans = round(math.sqrt(f1**2 + f2**2), 1)
        q = f"[Savol #{qid:,} / 4,000,000] O'zaro 90° burchak ostida ta'sir etuvchi F₁ = {f1} N va F₂ = {f2} N kuchlarning teng ta'sir etuvchisini (N) toping."
        opts, idx = _make_options(rng, ans, [f1 + f2, abs(f1 - f2), round(ans + 5, 1)])
    elif q_type == 6:
        c = rng.randint(10, 400)
        u = rng.randint(20, 600)
        ans = round((c * 1e-6 * (u**2)) / 2, 3)
        q = f"[Savol #{qid:,} / 4,000,000] Sig'imi {c} mkF bo'lgan kondensator {u} V kuchlanishgacha zaryadlandi. Energiyasini (J) toping."
        opts, idx = _make_options(rng, ans, [round(c * 1e-6 * u, 3), round(ans * 2, 3), c * u])
    elif q_type == 7:
        t = rng.randint(2, 30)
        ans = round(10 * (t**2) / (4 * (math.pi**2)), 2)
        q = f"[Savol #{qid:,} / 4,000,000] Matematik mayatnikning davri {t} s bo'lsa, ipi uzunligini (m) toping (g = 10 m/s², π ≈ 3.14)."
        opts, idx = _make_options(rng, ans, [round(ans * 2, 2), round(t * 2.5, 2), t**2])
    else:
        q_charge = rng.randint(2, 80)
        b_ind = rng.randint(2, 40)
        v = rng.randint(5, 90)
        ans = q_charge * b_ind * v
        q = f"[Savol #{qid:,} / 4,000,000] {q_charge} Kl zaryad {b_ind} Tl magnit maydonga tik ravishda {v} m/s tezlik bilan kirdi. Lorens kuchini (N) toping."
        opts, idx = _make_options(rng, ans, [q_charge * b_ind, ans // 2, ans + 20])
    return (q, opts, idx)

