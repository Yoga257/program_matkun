import math
import re

# =========================
# HELPER
# =========================
def rapikan_fungsi(expr):
    expr = expr.replace(" ", "")
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*x', expr)
    expr = re.sub(r'(x)(\d)', r'\1*\2', expr)
    return expr

# =========================
# TURUNAN ALJABAR
# =========================
def turunan_aljabar_dinamis(fx, x):
    fx = rapikan_fungsi(fx)

    try:
        h = 1e-6
        return round(
            (eval(fx, {"x": x + h, "math": math}) -
             eval(fx, {"x": x - h, "math": math})) / (2 * h),
            6
        )
    except:
        return "Fungsi tidak valid"

# =========================
# TURUNAN TRIGONOMETRI
# =========================
def turunan_trigonometri_dinamis(fx, x):
    fx = rapikan_fungsi(fx)

    if fx == "sin(x)":
        return round(math.cos(x), 6)
    elif fx == "cos(x)":
        return round(-math.sin(x), 6)
    elif fx == "tan(x)":
        return round(1 / (math.cos(x) ** 2), 6)
    else:
        return "Fungsi trigonometri tidak didukung"
