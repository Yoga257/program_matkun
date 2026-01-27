import math
import re

def rapikan_fungsi(expr):
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*\2', expr)
    return expr

def limit_aljabar_dinamis(fx, a):
    fx = rapikan_fungsi(fx)

    # δ kecil (mendekati definisi limit)
    delta = 1e-6

    try:
        x_kiri = a - delta
        x_kanan = a + delta

        f_kiri = eval(fx, {"x": x_kiri, "math": math})
        f_kanan = eval(fx, {"x": x_kanan, "math": math})

        # cek apakah limit kiri dan kanan sama
        if abs(f_kiri - f_kanan) < 1e-5:
            return round((f_kiri + f_kanan) / 2, 6)
        else:
            return "Limit kiri ≠ limit kanan (limit tidak ada)"

    except ZeroDivisionError:
        return "Limit tak hingga / tidak terdefinisi"
    
def rapikan_fungsi(expr):
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*x', expr)
    expr = re.sub(r'(x)(\d)', r'\1*\2', expr)
    return expr

def limit_tak_hingga_numerik(fx):
    import math, re

    def rapikan_fungsi(expr):
        expr = expr.replace("^", "**")
        expr = re.sub(r'(\d)(x)', r'\1*x', expr)
        expr = re.sub(r'(x)(\d)', r'\1*\2', expr)
        return expr

    fx = rapikan_fungsi(fx)

    nilai_x = [1e2, 1e3, 1e4, 1e5, 1e6]
    hasil = []

    try:
        for x in nilai_x:
            hasil.append(eval(fx, {"x": x, "math": math}))
    except ZeroDivisionError:
        return "∞"
    except:
        return "Error fungsi"

    # ===== CEK +∞ =====
    if hasil[-1] > hasil[-2] and abs(hasil[-1]) > 1e6:
        return "∞"

    # ===== CEK -∞ =====
    if hasil[-1] < hasil[-2] and abs(hasil[-1]) > 1e6:
        return "-∞"

    # ===== CEK KONVERGEN (TREND MENDEKAT) =====
    d1 = abs(hasil[-1] - hasil[-2])
    d2 = abs(hasil[-2] - hasil[-3])

    if d1 < d2 and d1 < 1e-3:
        return round(hasil[-1], 6)

    return "Limit tak hingga tidak konvergen"
