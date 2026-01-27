import math
import re

# =========================
# HELPER
# =========================
def rapikan_fungsi(expr):
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*x', expr)
    expr = re.sub(r'(x)(\d)', r'\1*\2', expr)
    return expr

# =========================
# LIMIT ALJABAR (x -> a)
# =========================
def limit_aljabar_dinamis(fx, a):
    fx = rapikan_fungsi(fx)
    delta = 1e-6

    try:
        kiri = eval(fx, {"x": a - delta, "math": math})
        kanan = eval(fx, {"x": a + delta, "math": math})

        if abs(kiri - kanan) < 1e-5:
            return round((kiri + kanan) / 2, 6)
        else:
            return "Limit kiri ≠ limit kanan"

    except ZeroDivisionError:
        return "Limit tak hingga / tidak terdefinisi"
    except:
        return "Error fungsi"

# =========================
# LIMIT TAK HINGGA (x -> ∞)
# =========================
def limit_tak_hingga_numerik(fx):
    fx = rapikan_fungsi(fx)

    titik = [1e2, 1e3, 1e4, 1e5, 1e6]
    hasil = []

    try:
        for x in titik:
            hasil.append(eval(fx, {"x": x, "math": math}))
    except ZeroDivisionError:
        return "∞"
    except:
        return "Error fungsi"

    if abs(hasil[-1]) > 1e6:
        return "∞" if hasil[-1] > 0 else "-∞"

    d1 = abs(hasil[-1] - hasil[-2])
    d2 = abs(hasil[-2] - hasil[-3])

    if d1 < d2:
        return round(hasil[-1], 6)

    return "Limit tak hingga tidak konvergen"
