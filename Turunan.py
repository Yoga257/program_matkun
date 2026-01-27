import math
import re

def rapikan_fungsi(expr):
    expr = expr.replace("^", "**")
    expr = re.sub(r'(\d)(x)', r'\1*x', expr)
    return expr

# =========================
# TURUNAN ALJABAR
# =========================
def turunan_aljabar_dinamis(fx, x):
    fx = rapikan_fungsi(fx)

    try:
        h = 1e-6
        return (eval(fx, {"x": x+h}) - eval(fx, {"x": x-h})) / (2*h)
    except:
        return "Fungsi tidak valid"

# =========================
# TURUNAN TRIGONOMETRI
# =========================
def turunan_trigonometri_dinamis(fx, x):
    fx = rapikan_fungsi(fx)

    if fx == "sin(x)":
        return math.cos(x)
    if fx == "cos(x)":
        return -math.sin(x)
    if fx == "tan(x)":
        return 1/(math.cos(x)**2)

    return "Fungsi trigonometri tidak didukung"
