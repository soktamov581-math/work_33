# FunSimple4
def Triangle(a: float, b: float, c: float):
    """Uchburchakning perimetri va yuzini hisoblaydi"""
    p = a + b + c
    s = (p / 2) * ((p / 2 - a) * (p / 2 - b) * (p / 2 - c)) ** 0.5
    print("Perimetr:", p)
    print("Yuza:", s)


# FunSimple5
def RectPS(x1: int, y1: int, x2: int, y2: int):
    """To‘rtburchakning perimetri va yuzini hisoblaydi"""
    width = abs(x2 - x1)
    height = abs(y2 - y1)
    print("Perimetr:", 2 * (width + height))
    print("Yuza:", width * height)


# FunSimple6
def DigitCountSum(a: int, b: int, c: int):
    """Raqamlar soni va raqamlar yig‘indisini hisoblaydi"""
    def count_and_sum(n):
        s = str(abs(n))
        return len(s), sum(int(d) for d in s)
    
    for x in [a, b, c]:
        cnt, sm = count_and_sum(x)
        print(x, "→ raqamlar soni:", cnt, "yig‘indisi:", sm)
