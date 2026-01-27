import math
import re

# =========================
# HELPER (SATU-SATUNYA)
# =========================
def rapikan_fungsi(expr):
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*\2', expr)
    expr = re.sub(r'(x)(\d)', r'\1*\2', expr)
    return expr

# =========================
# FUNGSI KOMPOSISI
# =========================
def komposisi_pilih(fx, gx, x, mode):
    fx = rapikan_fungsi(fx)
    gx = rapikan_fungsi(gx)

    if mode == "fog":
        g = eval(gx, {"x": x, "math": math})
        return eval(fx, {"x": g, "math": math})

    elif mode == "gof":
        f = eval(fx, {"x": x, "math": math})
        return eval(gx, {"x": f, "math": math})

    else:
        return "Mode tidak valid"

# =========================
# FUNGSI INVERS (LINEAR)
# =========================
def rapikan_linear(expr):
    expr = expr.replace(" ", "")
    expr = re.sub(r'(\d)(x)', r'\1*x', expr)  # 2x → 2*x
    return expr

def invers_fungsi(fx, x):
    fx = rapikan_linear(fx)

    match = re.match(r'^([+-]?\d*)\*?x([+-]\d+)?$', fx)
    if not match:
        return "Hanya mendukung fungsi linear ax + b"

    a_str, b_str = match.groups()

    if a_str in ("", "+"):
        a = 1
    elif a_str == "-":
        a = -1
    else:
        a = int(a_str)

    b = int(b_str) if b_str else 0

    return (x - b) / a

# =========================
# FUNGSI eksplisit
# =========================
def fungsi_eksplisit(fx, x):
    fx = rapikan_fungsi(fx)
    return eval(fx, {"x": x, "math": math})


# =========================
# FUNGSI implisit
# =========================

def fungsi_implisit(x):
    r = 5  # dari x² + y² = 25
    if x**2 > r**2:
        return "Tidak ada solusi"

    y1 = math.sqrt(r**2 - x**2)
    y2 = -y1
    return y1, y2


# =========================
# FUNGSI konstanta
# =========================
def fungsi_konstanta(c):
    return c