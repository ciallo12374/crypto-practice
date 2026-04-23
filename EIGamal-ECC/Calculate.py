from Point import Point

class Calculate:
    def __init__(self, X: Point, Y: Point, p, para: Point):
        self.X = X
        self.Y = Y
        self.p = p
        self.para = para

    def oppo_num(X: Point, p):
        if not X.is_inf:
            X.y = -X.y % p
            return X
        else:
            return Point(None, None, is_inf=True)

    def normal_add(self):
        if self.X.is_inf:
            return self.Y
        if self.Y.is_inf:
            return self.X
        if self.X.x == self.Y.x and (self.X.y + self.Y.y) % self.p == 0:
            return Point(None, None, is_inf=True)
        if not self.X.is_inf and not self.Y.is_inf:
            if self.X != self.Y:
                numerator = (self.Y.y - self.X.y) % self.p
                denominator = (self.Y.x - self.X.x) % self.p
                lamb = numerator * pow(denominator, -1, self.p) % self.p
            else:
                numerator = (3 * self.X.x * self.X.x + self.para.x) % self.p
                denominator = (2 * self.X.y) % self.p
                lamb = numerator * pow(denominator, -1, self.p) % self.p

            x3 = (lamb ** 2 - self.X.x - self.Y.x) % self.p
            y3 = (lamb * (self.X.x - x3) - self.X.y) % self.p

            Z = Point(x3, y3)
            return Z

        elif not self.X.is_inf and self.Y.is_inf:
            return self.Y
        elif self.X.is_inf and not self.Y.is_inf:
            return self.X
        else:
            return "O"


class multi:
    def __init__(self, G: Point, k, p, para: Point):
        self.G = G
        self.k = k
        self.p = p
        self.para = para

    def normal_multi(self):
        k = self.k
        result = Point(None, None, is_inf=True)
        addend = self.G
        while k > 0:
            if k & 1:
                cal = Calculate(addend, addend, self.p, self.para)
                result = Calculate(addend, result, self.p, self.para).normal_add()
                addend = cal.normal_add()

            else:
                cal = Calculate(addend, addend, self.p, self.para)
                addend = cal.normal_add()
            k >>= 1

        return result


if __name__ == "__main__":
    # 曲线 y² = x³ + 2x + 2 (mod 17)
    p = 17
    a = Point(2, 3)
    G = Point(5, 1)

    # 测试 5 * G
    mul = multi(G, 5, p, a)
    result = mul.normal_multi()
    print(f"5 * G = {result}")  # 应该是 (9, 16)

    # 测试 19 * G（阶）
    mul = multi(G, 19, p, a)
    result = mul.normal_multi()
    print(f"19 * G = {result}")  # 应该是 O