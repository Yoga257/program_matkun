from flask import Flask, render_template, request
import matematika as m

app = Flask(__name__)

@app.route("/")
def index():
    menu = [
        {"id": 1, "judul": "Fungsi"},
        {"id": 2, "judul": "Turunan"},
        {"id": 3, "judul": "Limit"}
    ]
    return render_template("index.html", menu=menu)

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
    return render_template("detail.html", sub=sub, judul=judul, id=id, parent_url="/")

@app.route("/menu/<int:id>/sub/<int:sid>", methods=["GET","POST"])
def hitung(id, sid):
    hasil = None
    judul = ""
    rumus = ""
    if sid == 1:
        judul="Fungsi Invers"
        if request.method=="POST":
            fx=request.form["fx"]
            x=float(request.form["x"])
            hasil=m.invers_fungsi(fx,x)
    # … dan seterusnya sama seperti di contoh.py
    return render_template(
        "sub.html", judul=judul, rumus=rumus, hasil=hasil, parent_url=f"/menu/{id}"
    )
