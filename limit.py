import math
import re

def rapikan_fungsi(expr):
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*x', expr)
    return expr

# =========================
# LIMIT ALJABAR
# =========================
def limit_aljabar_dinamis(fx, a):
    fx = rapikan_fungsi(fx)
    h = 1e-6

    try:
        kiri = eval(fx, {"x": a-h})
        kanan = eval(fx, {"x": a+h})

        if abs(kiri-kanan) < 1e-4:
            return round((kiri+kanan)/2, 6)
        return "Limit kiri ≠ kanan"
    except ZeroDivisionError:
        return "Tak terdefinisi"
    except:
        return "Error"

# =========================
# LIMIT TAK HINGGA
# =========================
def limit_tak_hingga_numerik(fx):
    fx = rapikan_fungsi(fx)

    nilai = []
    for x in [1e2,1e3,1e4,1e5]:
        try:
            nilai.append(eval(fx, {"x": x}))
        except:
            return "Error"

    if abs(nilai[-1]) > 1e6:
        return "∞" if nilai[-1] > 0 else "-∞"

    if abs(nilai[-1]-nilai[-2]) < 1e-3:
        return round(nilai[-1],6)

    return "Tidak konvergen"
