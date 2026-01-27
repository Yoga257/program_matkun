import math
import re

def rapikan_fungsi(expr):
    expr = expr.replace(" ", "")
    expr = re.sub(r'(\d)(x)', r'\1*\2', expr)
    expr = re.sub(r'(x)(\d)', r'\1*\2', expr)
    return expr

# =========================
# TURUNAN ALGEBAR
# =========================
def turunan_aljabar_dinamis(fx, x):
    fx = rapikan_fungsi(fx)

    match_pangkat = re.match(r'([+-]?\d*)\*?x\^(\d+)$', fx)
    if match_pangkat:
        a_str, n_str = match_pangkat.groups()
        if a_str in ("", "+"):
            a = 1
        elif a_str == "-":
            a = -1
        else:
            a = int(a_str)
        n = int(n_str)
        return a * n * (x ** (n - 1))

    match_linear = re.match(r'([+-]?\d*)\*?x$', fx)
    if match_linear:
        a_str = match_linear.group(1)
        if a_str in ("", "+"):
            a = 1
        elif a_str == "-":
            a = -1
        else:
            a = int(a_str)
        return a

    if re.match(r'[+-]?\d+$', fx):
        return 0

    return "Bentuk fungsi tidak didukung"

# =========================
# TURUNAN TRIGONOMETRI
# =========================
def turunan_trigonometri_dinamis(fx, x):
    fx = rapikan_fungsi(fx)

    if fx == "sin(x)":
        return math.cos(x)
    elif fx == "cos(x)":
        return -math.sin(x)
    elif fx == "tan(x)":
        return 1 / (math.cos(x) ** 2)
    elif fx == "cot(x)":
        return -1 / (math.sin(x) ** 2)
    elif fx == "sec(x)":
        return math.tan(x) / math.cos(x)
    elif fx == "csc(x)":
        return -1 / (math.tan(x) * math.sin(x))
    else:
        return "Fungsi trigonometri tidak didukung"
