import sys, os
sys.path.append(os.path.dirname(__file__))

from flask import Flask, render_template, request
import matematika as m   # module buatan sendiri

app = Flask(__name__)

@app.route("/")
def index():
    menu = [
        {"id": 1, "judul": "Fungsi"},
        {"id": 2, "judul": "Turunan"},
        {"id": 3, "judul": "Limit"}
    ]
    return render_template("basse.html", menu=menu)


@app.route("/menu/<int:id>")
def menu2(id):
    if id == 1:
        sub = [
            {"sid": 1, "judul": "Fungsi Invers"},
            {"sid": 2, "judul": "Fungsi Komposisi"},
            {"sid": 3, "judul": "Fungsi Konstanta"},
            {"sid": 4, "judul": "Fungsi Eksplisit"},
            {"sid": 5, "judul": "Fungsi Implisit"}
        ]
        judul = "Fungsi"

    elif id == 2:
        sub = [
            {"sid": 6, "judul": "Turunan Aljabar"},
            {"sid": 7, "judul": "Turunan Trigonometri"}
        ]
        judul = "Turunan"

    elif id == 3:
        sub = [
            {"sid": 8, "judul": "Limit Aljabar"},
            {"sid": 9, "judul": "Limit Tak Hingga"}
        ]
        judul = "Limit"

    return render_template(
        "detail.html",
        sub=sub,
        judul=judul,
        id=id,
        parent_url="/"          # ⬅️ KEMBALI KE INDEX
    )


@app.route("/menu/<int:id>/sub/<int:sid>", methods=["GET", "POST"])
def hitung(id, sid):
    hasil = None
    judul = ""
    rumus = ""

    # ====== FUNGSI ======
    if sid == 1:
        judul = "Fungsi Invers"
        rumus = "f(x)=ax+b → f⁻¹(x)=(x-b)/a"
        if request.method == "POST":
            fx = request.form["fx"]
            x = float(request.form["x"])
            hasil = m.invers_fungsi(fx, x)

    elif sid == 2:
        judul = "Fungsi Komposisi"
        rumus = "f(x)=2x, g(x)=x+3 → (f∘g)(x)=2(x+3)"
        if request.method == "POST":
            fx = request.form["fx"]
            gx = request.form["gx"]
            mode = request.form["mode"]
            x = float(request.form["x"])
            hasil = m.komposisi_pilih(fx, gx, x, mode)

    elif sid == 3:
        judul = "Fungsi Konstanta"
        rumus = "f(x)=c"
        if request.method == "POST":
            c = float(request.form["x"])
            hasil = m.fungsi_konstanta(c)

    elif sid == 4:
        judul = "Fungsi Eksplisit"
        rumus = "f(x) = bebas (contoh: 2x^3 + x)"
        if request.method == "POST":
            fx = request.form["fx"]
            x = float(request.form["x"])
            hasil = m.fungsi_eksplisit(fx, x)

    elif sid == 5:
        judul = "Fungsi Implisit"
        rumus = "x² + y² = 25"
        if request.method == "POST":
            x = float(request.form["x"])
            hasil = m.fungsi_implisit(x)

    # ====== TURUNAN ======
    elif sid == 6:
        judul = "Turunan Aljabar"
        rumus = "f(x)=3x² + 2x → f'(x)=6x + 2"
        if request.method == "POST":
            fx = request.form["fx"]
            x = float(request.form["x"])
            hasil = m.turunan_aljabar_dinamis(fx, x)

    elif sid == 7:
        judul = "Turunan Trigonometri"
        rumus = "f(x)=sin(x) → f'(x)=cos(x)"
        if request.method == "POST":
            fx = request.form["fx"]
            x = float(request.form["x"])
            hasil = m.turunan_trigonometri_dinamis(fx, x)

    # ====== LIMIT ======
    elif sid == 8:
        judul = "Limit Aljabar"
        rumus = "lim x→2 (x²-4)/(x-2) = 4"
        if request.method == "POST":
            fx = request.form["fx"]
            a = float(request.form["x"])
            hasil = m.limit_aljabar_dinamis(fx, a)

    elif sid == 9:
        judul = "Limit Tak Hingga"
        rumus = "lim x→∞ f(x)"
        if request.method == "POST":
            fx = request.form["fx"]
            hasil = m.limit_tak_hingga_numerik(fx)

    return render_template(
        "sub.html",
        judul=judul,
        rumus=rumus,
        hasil=hasil,
        parent_url=f"/menu/{id}"   # ⬅️ KEMBALI KE DETAIL
    )

if __name__ == "__main__":
<<<<<<<< HEAD:app.py
    app.run()
========
    app.run(debug=True)
>>>>>>>> fc2e056:api/contoh.py

