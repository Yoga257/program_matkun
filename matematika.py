from fungsi import komposisi_pilih, invers_fungsi, fungsi_konstanta, fungsi_eksplisit, fungsi_implisit
from turunan import turunan_aljabar_dinamis, turunan_trigonometri_dinamis
from limit import limit_aljabar_dinamis, limit_tak_hingga_numerik

if __name__ == "__main__":
    print(komposisi_pilih("2*x", "x+3", 2, "fog"))
invers_fungsi("2*x+4", 10)
fungsi_konstanta(5)
fungsi_eksplisit("2*x+3", 2)
fungsi_implisit(3)
turunan_aljabar_dinamis("3*x^2", 2)
turunan_trigonometri_dinamis("sin(x)", 0)
limit_aljabar_dinamis(fx="(x^2 - 4)/(x - 2)", a=2)
limit_tak_hingga_numerik("(3*x^2+2*x)/(x^2-1)")   # 3
limit_tak_hingga_numerik("(2*x+1)/(x)")         # 2
limit_tak_hingga_numerik("(x^2)/(x)")           # ∞
limit_tak_hingga_numerik("(x)/(x^2)")           # 0