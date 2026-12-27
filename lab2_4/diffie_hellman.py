from collections import defaultdict
from dataclasses import dataclass, field
from random import randint, seed


@dataclass
class Curve:
    a: int
    b: int
    p: int

    def __hash__(self) -> int:
        return hash((self.a, self.b, self.p))


@dataclass
class Point:
    x: int
    y: int
    curve: Curve
    is_zero_: bool = field(default=False)

    def is_zero(self):
        return self.is_zero_

    @classmethod
    def zero(cls, curve: Curve):
        return cls(0, 0, curve, is_zero_=True)

    def __add__(self, other: Point):
        if other.is_zero():
            return self
        if self.is_zero():
            return other
        other: Point = other

        if self.curve != other.curve:
            raise ValueError("Different curves")

        p = self.curve.p
        if self.x == other.x and self.y == other.y:
            if self.y == 0:
                return Point.zero(self.curve)
            k = ((3 * pow(self.x, 2, p) + self.curve.a) * pow(2 * self.y, -1, p)) % p
            x3 = (pow(k, 2, p) - 2 * self.x) % p
            y3 = (k * (self.x - x3) - self.y) % p
            return Point(x3, y3, self.curve)
        elif self.x != other.x:
            k = ((other.y - self.y) * pow(other.x - self.x, -1, p)) % p
            x3 = (pow(k, 2, p) - self.x - other.x) % p
            y3 = (k * (self.x - x3) - self.y) % p
            return Point(x3, y3, self.curve)
        else:
            return Point.zero(self.curve)

    def __mul__(self, m: int) -> Point:
        acc = self
        result = Point.zero(self.curve)
        while m > 0:
            if m % 2 == 1:
                result = acc + result
            acc = acc + acc
            m //= 2
        return result

    def __hash__(self) -> int:
        return hash((self.x, self.y, self.is_zero_, hash(self.curve)))


# Parameters for id-tc26-gost-3410-12-512-paramSetA from P 50.1.114-2016
# https://tc26.ru/standard/rs/%D0%A0%2050.1.114-2016.pdf
P = 0x00FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFDC7
A = 0x00FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFDC4
B = 0x00E8C2505DEDFC86DDC1BD0B2B6667F1DA34B82574761CB0E879BD081CFD0B6265EE3CB090F30D27614CB4574010DA90DD862EF9D4EBEE4761503190785A71C760
M = 0x00FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF27E69532F48D89116FF22B8D4E0560609B4B38ABFAD2B85DCACDB1411F10B275
Q = 0x00FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF27E69532F48D89116FF22B8D4E0560609B4B38ABFAD2B85DCACDB1411F10B275
X = 0x03
Y = 0x7503CFE87A836AE3A61B8816E25450E6CE5E1C93ACF1ABC1778064FDCBEFA921DF1626BE4FD036E93D75E6A50E3A41E98028FE5FC235F5B889A589CB5215F2A4
G = Point(X, Y, Curve(A, B, P))


# noinspection pep8-naming
def main():
    print("Elliptic curve Diffie-Hellman ephemeral")
    print("The private keys are ephemeral, meaning users generate them on every connection")
    print("No need to generate private keys by server, therefore don't ask for number of users")
    print("We don't digitally sign the ephemeral keys, would be vulnerable for MITM attacks")
    print()
    print("Public elliptic curve parameters (id-tc26-gost-3410-12-512-paramSetA):")
    print("y = x^3 + ax + b (mod p)")
    print(f"a = 0x{A:x}")
    print(f"b = 0x{B:x}")
    print(f"p = 0x{P:x}")
    print(f"G = ({X}, 0x{Y:x})")
    print(f"Number of points: 0x{Q:x}")
    print()

    # We set seed for educational purposes, and then we obviously don't need a strong cryptographic random generator
    seed(0)
    a_e = randint(1, Q - 1)
    b_e = randint(1, Q - 1)
    a_P = G * a_e
    b_P = G * b_e
    a_S = b_P * a_e
    b_S = a_P * b_e

    print(f"Alice generates ephemeral key a_e")
    print(f"a_e = 0x{a_e}")
    print(f"Alice calculates ephemeral point [a_e]G and shares with Bob")
    print(f"[a_e]G = (0x{a_P.x:x}, \n\t\t0x{a_P.y:x})")
    print(f"Alice gets [b_e]G from Bob")
    print(f"[b_e]G = (0x{b_P.x:x}, \n\t\t0x{b_P.y:x})")
    print(f"Alice calculate [a_e]([b_e]G) and uses it as their private session key")
    print(f"[a_e]([b_e]G) = (0x{a_S.x:x}, \n\t\t\t\t0x{a_S.y:x})")

    print()

    print(f"Bob generates ephemeral key b_e")
    print(f"b_e = 0x{b_e}")
    print(f"Bob calculates ephemeral point [b_e]G and shares with Alice")
    print(f"[b_e]G = (0x{b_P.x:x}, \n\t\t0x{b_P.y:x})")
    print(f"Bob gets [a_e]G from Alice")
    print(f"[a_e]G = (0x{a_P.x:x}, \n\t\t0x{a_P.y:x})")
    print(f"Bob calculate [b_e]([a_e]G) and uses it as their private session key")
    print(f"[b_e]([a_e]G) = (0x{b_S.x:x}, \n\t\t\t\t0x{b_S.y:x})")




    pass


if __name__ == "__main__":
    main()
