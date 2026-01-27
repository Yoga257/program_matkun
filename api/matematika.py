from api.fungsi import (
    komposisi_pilih,
    invers_fungsi,
    fungsi_konstanta,
    fungsi_eksplisit,
    fungsi_implisit
)
from api.turunan import (
    turunan_aljabar_dinamis,
    turunan_trigonometri_dinamis
)
from api.limit import (
    limit_aljabar_dinamis,
    limit_tak_hingga_numerik
)

if __name__ == "__main__":
    print(komposisi_pilih("2*x", "x+3", 2, "fog"))
    print(invers_fungsi("2*x+4", 10))
    print(fungsi_konstanta(5))
    print(fungsi_eksplisit("2*x+3", 2))
    print(fungsi_implisit(3))
    print(turunan_aljabar_dinamis("3*x^2", 2))
    print(turunan_trigonometri_dinamis("sin(x)", 0))
    print(limit_aljabar_dinamis("(x^2-4)/(x-2)", 2))
    print(limit_tak_hingga_numerik("(3*x^2+2*x)/(x^2-1)"))
