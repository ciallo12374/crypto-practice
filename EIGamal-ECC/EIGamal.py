from Point import Point
import Calculate
import random

class ELGamal:
    def __init__(self, n, G: Point, para: Point, p, kappa = 100):
        self.n = n
        self.G = G
        self.para = para
        self.d = random.randint(1, n - 1)
        self.p = p
        self.kappa = kappa

    def public_key(self):
        H = Calculate.multi(self.G, self.d, self.p, self.para).normal_multi()
        return H


    def encrypt(self, m):
        H = self.public_key()
        M = Calculate.multi(self.G, m, self.p, self.para).normal_multi()
        k = random.randint(1, self.n - 1)
        C1 = Calculate.multi(self.G, k, self.p, self.para).normal_multi()
        kH = Calculate.multi(H, k, self.p, self.para).normal_multi()
        C2 = Calculate.Calculate(M, kH, self.p, self.para).normal_add()
        C = (C1, C2)
        return C

    def decrypt(self, C):
        C1 = C[0]
        C2 = C[1]
        M = Calculate.Calculate(C2, Calculate.Calculate.oppo_num((Calculate.multi(C1, self.d, self.p, self.para).normal_multi()), self.p), self.p, self.para).normal_add()
        return M


if __name__ == "__main__":
    # 曲线 y² = x³ + 2x + 2 (mod 17)
    p = 17
    a = Point(2, 3)  # 曲线参数 a=2, b=3
    G = Point(5, 1)  # 生成元
    n = 19  # G 的阶

    # 创建 ElGamal 实例
    elg = ELGamal(n, G, a, p)

    print("=" * 40)
    print("椭圆曲线 ElGamal 加密测试")
    print("=" * 40)
    print(f"曲线: y² = x³ + {a.x}x + {a.y} mod {p}")
    print(f"生成元 G = {G}")
    print(f"G 的阶 n = {n}")
    print(f"私钥 d = {elg.d}")
    print(f"公钥 H = {elg.public_key()}")
    print("=" * 40)

    # 测试多个明文
    test_messages = [1, 2, 3, 4, 5]

    print("\n加密解密测试:")
    print("-" * 40)

    for m in test_messages:
        # 加密
        C = elg.encrypt(m)
        C1, C2 = C

        # 解密
        M_dec = elg.decrypt(C)

        print(f"明文 m = {m}")
        print(f"  密文 C1 = {C1}")
        print(f"  密文 C2 = {C2}")
        print(f"  解密结果 M = {M_dec}")

        # 验证：计算 m*G 并与解密结果比较
        mG = Calculate.multi(G, m, p, a).normal_multi()
        if not M_dec.is_inf and M_dec.x == mG.x and M_dec.y == mG.y:
            print(f"  ✓ 解密成功")
        else:
            print(f"  ✗ 解密失败")
        print("-" * 30)

    print("=" * 40)
    print("测试完成")