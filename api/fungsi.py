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
# KOMPOSISI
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

    return "Mode tidak valid"

# =========================
# INVERS LINEAR
# =========================
def invers_fungsi(fx, x):
    fx = rapikan_fungsi(fx)

    match = re.match(r'^([+-]?\d*)\*?x([+-]\d+)?$', fx)
    if not match:
        return "Hanya mendukung ax + b"

    a_str, b_str = match.groups()

    if a_str in ("", "+"):
        a = 1
    elif a_str == "-":
        a = -1
    else:
        a = float(a_str)

    b = float(b_str) if b_str else 0

    return (x - b) / a

# =========================
# EKSPLISIT
# =========================
def fungsi_eksplisit(fx, x):
    fx = rapikan_fungsi(fx)
    return eval(fx, {"x": x, "math": math})

# =========================
# IMPLISIT
# =========================
def fungsi_implisit(x):
    r = 5
    if x**2 > r**2:
        return "Tidak ada solusi"
    y = math.sqrt(r**2 - x**2)
    return (y, -y)

# =========================
# KONSTANTA
# =========================
def fungsi_konstanta(c):
    return c
